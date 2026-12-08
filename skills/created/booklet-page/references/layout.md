# Layout — booklet page

All numbers are from the working build (`templates/booklet-page.html`) at 1920×1080.
Change copy, not geometry; the camera math assumes these sizes.

## Page

| Property | Value |
| --- | --- |
| stage | `#ffffff`, `overflow: hidden` |
| camera | full frame, `transform-origin: 50% 50%` |
| page | `2112 × 2960` at `left: -96px; top: -40px` |
| page padding | `92px 200px 0` |
| page ink | `#0b0b0d` on `#ffffff` with a `#f6f6f3` wash at 22%/30% |
| body ink | `#2a2a30` |
| column width | left `806px`, right `760px` |
| column gap | `146px` |
| columns margin-top | `97px` |
| body type | `21px / 30px`, justified, `hyphens: auto` |

The page is portrait and oversized on purpose: at 1.0× the camera sees a crop of it (title
plus the first screenful), which is what makes it read as a photographed page rather than
a slide. The bottom of the page never enters frame; do not shorten it to fit.

## Header

| Element | Spec |
| --- | --- |
| kicker | JetBrains Mono 15px, `letter-spacing: .32em`, uppercase, `#8a8a93` |
| kicker margin | `0 0 22px`, centred |
| title | 54px / 1.14, weight 800, uppercase, `letter-spacing: -.005em`, max-width 1560px, centred, 2 lines max |
| rule | 340 × 1px, `rgba(42,32,26,.28)`, `30px` under the title, centred |

## Body

| Element | Spec |
| --- | --- |
| paragraph | `margin: 0 0 16px` |
| section heading | `h2` 21px / 1.2, weight 700, `margin: 24px 0 10px`, `#0b0b0d` |
| drop cap | `float: left`, 92px / .8, weight 800, `padding: 8px 12px 0 0` |
| list | `list-style: none`, `margin: 6px 0 16px` |
| list item | `padding-left: 40px`, 21px / 30px, 4px apart |
| list number | absolute at `left: 0`, `width: 28px`, right-aligned, `#6f6f79` |
| paragraph after list | `margin-top: 70px` (`#bpr-steps + p`) |

## Highlight

| Element | Spec |
| --- | --- |
| fill | `rgba(184,240,106,.42)` |
| rule | `border-bottom: 2px solid #86c93c` |
| blend | `mix-blend-mode: multiply` |
| radius | `2px` |
| application | per-character `backgroundColor` tween; the span's text stays in the HTML |

A full-line `.bpr-hl` bar (absolute, `height: 27px`, `top: 4px`, `left: 38px`) exists for
line-level marks. Do not use both on the same line.

## Paper dressing

| Layer | Value |
| --- | --- |
| vignette | `radial-gradient(115% 92% at 50% 45%, transparent 58%, rgba(0,0,0,.07))` |
| grain | SVG fractalNoise, `baseFrequency .82`, 3 octaves, 300px tile, `opacity: .15`, multiply |
| dust | SVG dots `#46392c`, r 0.9–1.6, `opacity: .22`, multiply |
| pen | 56×56 SVG marker: body `#111114`, clip `#2a2a33`, tip `#b8f06a`, nib `#86c93c`, rotated −24°, flipped horizontally |

Dust and grain live on the stage, not the page, so they do not zoom with the camera.
Vignette sits above both. Keep all three under 0.25 — above that the white page looks dirty
instead of printed.

## Typeface

- Display/body: `Inter` (bundled), weight 800 title, 700 headings, 400 body.
- Kicker: `JetBrains Mono` (bundled), 500.
- Italics for book titles inside body copy (`<em>`).
No `@font-face`, no extra families.
