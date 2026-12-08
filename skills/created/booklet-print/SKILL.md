---
name: booklet-print
description: >
  Turn a PDF into an A5 saddle-stitch booklet printed on A4: pad to a multiple of four,
  impose two pages per side, rotate the back sides, print fronts then backs, fold and
  staple. Use when someone says booklet, saddle stitch, zine, "print folded", "A4 folded
  in half", imposition, booklet-page print, or wants a PDF prepared for a home printer
  without a duplexer (e.g. Canon G1010).
---

# Booklet print (A5 on A4, saddle stitch)

A PDF of A4 pages becomes a folded A5 booklet: 4 A5 pages per A4 sheet (2 per side),
nested so the fold is the spine. The pages are scaled to 71%, so 12 pt body text prints
at about 8.5 pt. If the text must stay full size, reflow the source at A5 first — imposing
cannot fix that.

## Procedure

1. **Count pages.** Pad to the next multiple of 4 with blanks at the end.
2. **Impose** with the script in this skill:

   ```bash
   python3 scripts/impose_booklet.py in.pdf out-booklet.pdf
   ```

   Output is A4 landscape, one sheet side per PDF page, in print order.
3. **Test one sheet.** Print page 1 (front), flip the sheet end-over-end, print page 2
   (back). Fold it before printing the rest.
4. **Batch.** Print all fronts, flip the whole stack end-over-end, print all backs.
5. **Assemble.** Fold each sheet so the left half goes behind (small page number
   outside), crease hard, nest sheet 1 outermost, staple twice through the fold.

## Imposition

For N pages (N divisible by 4), sheet *k* (1 = outermost):

```
front (left | right) = (N - 2k + 2) | (2k - 1)
back  (left | right) = (2k)         | (N - 2k + 1)
```

Pattern to check by eye: **front = big | small, back = small | big.**

Example, N = 16:

| Sheet | Front | Back |
|---|---|---|
| 1 | 16 \| 1 | 2 \| 15 |
| 2 | 14 \| 3 | 4 \| 13 |
| 3 | 12 \| 5 | 6 \| 11 |
| 4 | 10 \| 7 | 8 \| 9 |

## Geometry

| Item | Value |
|---|---|
| Sheet | A4 landscape, 841.89 × 595.28 pt |
| Slot (page) | A5 portrait, half the sheet |
| Scale | 0.7067 (A4 → A5); keep aspect, center in slot |
| Raster | 300 dpi, JPEG q88 (≈7 MB for 8 sides) |

Adjust scale only if the input is not A4.

## Backs are rotated 180°

The script rotates every back side by 180° before saving. That is deliberate: it cancels
the printer's landscape handling when the stack is flipped end-over-end, and it is what
lands the back upright. Verified by printing one sheet and folding it.

If the printer duplexes differently (flip on long edge, or a real duplexer), the backs
may come out upside down. Pass `--no-rotate-back` and test one sheet before running a
batch. Do not guess: print sheet 1, fold, look.

## Printing

Manual duplex, no duplexer:

```bash
lp -d Canon-G1010 -o media=A4 -o media-type=Plain -P 1,3,5,7 out-booklet.pdf   # fronts
# flip the stack end-over-end (top edge to bottom), printed side down
lp -d Canon-G1010 -o media=A4 -o media-type=Plain -P 2,4,6,8 out-booklet.pdf   # backs
```

`-o media=A4` is required: the queue otherwise defaults to Letter and scales the sheet.
Flip is end-over-end, **not** left-to-right; the other way comes out upside down.

## Pitfalls

- **Pad before imposing.** A page count that is not a multiple of 4 produces a broken
  last sheet.
- **Blank pages belong at the end.** They fall on the inside back of the booklet and are
  invisible after folding. Do not scatter them.
- **Test sheet 1 first, always.** Rotation and flip direction are printer-specific; one
  sheet costs two minutes, a wrong batch costs the stack.
- **Do not install tools to do this.** `pdfjam` and the Python PDF libraries are often
  absent; the script needs only `pdftoppm` (poppler), `Pillow`, and `pdfinfo`. It builds
  the PDF by hand.
- **zsh globs.** `rm -f *.png` fails with `no matches found`; use `find . -name '*.png' -delete`.
- **Keep the vector source.** The booklet is rasterized; print from the original PDF if
  someone needs text-searchable output or a different trim size.

## Verify before batch

```bash
pdfinfo out-booklet.pdf        # Pages = N/2 sides, Page size A4 landscape
pdftoppm -r 60 -png -f 1 -l 2 out-booklet.pdf check
```

Sheet 1 front should be `blank | page 1`; sheet 1 back should show page 2 on one half,
and be upside down in the unrotated PDF (that is expected).
