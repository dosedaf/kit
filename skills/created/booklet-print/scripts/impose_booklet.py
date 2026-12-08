#!/usr/bin/env python3
"""Impose a PDF as an A5 saddle-stitch booklet on A4 sheets.

Pages are scaled to A5 slots, two per A4 landscape side, four per sheet.
Back sides are rotated 180 degrees by default (see SKILL.md).

Needs: pdftoppm/pdfinfo (poppler), Pillow.
"""

import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

A4_W_PT, A4_H_PT = 841.89, 595.28


def pdf_pages(path: Path) -> int:
    out = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, check=True).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    raise RuntimeError("pdfinfo did not report a page count")


def render(path: Path, outdir: Path, dpi: int) -> list[Path]:
    subprocess.run(
        ["pdftoppm", "-r", str(dpi), "-png", str(path), str(outdir / "page")],
        check=True,
    )
    files = sorted(outdir.glob("page-*.png"), key=lambda p: int(p.stem.split("-")[1]))
    if not files:
        raise RuntimeError("pdftoppm produced no pages")
    return files


def fit(path: Path, slot_w: int, slot_h: int) -> Image.Image:
    im = Image.open(path).convert("RGB")
    scale = min(slot_w / im.width, slot_h / im.height)
    size = (max(1, int(im.width * scale)), max(1, int(im.height * scale)))
    return im.resize(size, Image.LANCZOS)


def build_pdf(jpegs: list[Path], dst: Path) -> None:
    objs: list[bytes] = []

    def add(body: bytes) -> int:
        objs.append(body)
        return len(objs)

    catalog = add(b"")
    pages = add(b"")
    page_ids, content_ids, image_ids = [], [], []
    for _ in jpegs:
        page_ids.append(add(b""))
        content_ids.append(add(b""))
        image_ids.append(add(b""))

    kids = b" ".join(f"{i} 0 R".encode() for i in page_ids)
    objs[pages - 1] = b"<< /Type /Pages /Count %d /Kids [%s] >>" % (len(jpegs), kids)
    objs[catalog - 1] = b"<< /Type /Catalog /Pages %d 0 R >>" % pages

    for i, fn in enumerate(jpegs, start=1):
        data = fn.read_bytes()
        w, h = Image.open(fn).size
        objs[image_ids[i - 1] - 1] = (
            b"<< /Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace /DeviceRGB "
            b"/BitsPerComponent 8 /Filter /DCTDecode /Length %d >>\nstream\n" % (w, h, len(data))
        ) + data + b"\nendstream"
        cs = b"q %.4f 0 0 %.4f 0 0 cm /Im0 Do Q" % (A4_W_PT, A4_H_PT)
        objs[content_ids[i - 1] - 1] = (
            b"<< /Length %d >>\nstream\n" % len(cs)
        ) + cs + b"\nendstream"
        objs[page_ids[i - 1] - 1] = (
            b"<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %.2f %.2f] "
            b"/Resources << /XObject << /Im0 %d 0 R >> /ProcSet [/PDF /ImageC] >> "
            b"/Contents %d 0 R >>"
            % (pages, A4_W_PT, A4_H_PT, image_ids[i - 1], content_ids[i - 1])
        )

    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for idx, body in enumerate(objs, start=1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % idx + body + b"\nendobj\n"

    xref = len(out)
    out += b"xref\n0 %d\n" % (len(objs) + 1)
    out += b"0000000000 65535 f \n"
    for off in offsets[1:]:
        out += b"%010d 00000 n \n" % off
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (
        len(objs) + 1,
        xref,
    )
    dst.write_bytes(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--quality", type=int, default=88)
    ap.add_argument("--no-rotate-back", action="store_true")
    args = ap.parse_args()

    src = args.input.resolve()
    dst = args.output.resolve()
    total = pdf_pages(src)
    padded = total + (-total % 4)
    if padded != total:
        print(f"{total} pages -> padded to {padded} with {padded - total} blank page(s)")

    sheet_w = round(297 / 25.4 * args.dpi)
    sheet_h = round(210 / 25.4 * args.dpi)
    slot_w = sheet_w // 2
    slot_h = sheet_h

    with tempfile.TemporaryDirectory(prefix="booklet-") as tmp:
        tmpdir = Path(tmp)
        pages = render(src, tmpdir, args.dpi)

        def page(n: int) -> Image.Image:
            if n > total:
                return Image.new("RGB", (slot_w, slot_h), "white")
            return fit(pages[n - 1], slot_w, slot_h)

        sides: list[Path] = []
        for k in range(1, padded // 4 + 1):
            front = (padded - 2 * k + 2, 2 * k - 1)
            back = (2 * k, padded - 2 * k + 1)
            for pair, name, rotate in ((front, "front", False), (back, "back", not args.no_rotate_back)):
                canvas = Image.new("RGB", (sheet_w, sheet_h), "white")
                for i, n in enumerate(pair):
                    im = page(n)
                    canvas.paste(
                        im, (i * slot_w + (slot_w - im.width) // 2, (sheet_h - im.height) // 2)
                    )
                if rotate:
                    canvas = canvas.rotate(180)
                f = tmpdir / f"side-{len(sides) + 1:02d}-{name}.jpg"
                canvas.save(f, quality=args.quality)
                sides.append(f)
            print(f"sheet {k}: front {front[0]}|{front[1]}  back {back[0]}|{back[1]}")

        build_pdf(sides, dst)

    size_mb = os.path.getsize(dst) / 1e6
    print(f"wrote {dst} ({len(sides)} sides, {padded // 4} sheets, {size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
