---
name: booklet-page
description: >
  Build a booklet-page scene: a white paperback page with a mono chapter kicker, heavy
  uppercase title, hairline rule, two justified columns, a drop cap and a numbered list —
  then push the camera into the page and draw a green highlighter along the key sentence
  and list items with a pen cursor. Use when someone asks for a book page, booklet layout,
  paperback interior, Dungeon Crawler Carl-style page, "make it look printed", a page
  reveal or page zoom, or to highlight a quote as if marked in a book — in HyperFrames or
  any HTML→video composition.
---

# Booklet page

The look is a photograph of a printed page, not a slide: one portrait sheet, wider and
taller than the frame so it bleeds off both sides and the bottom, with editorial type,
then a single camera push and a highlighter pass. It reads as print because the page is
bigger than the camera and the copy is justified.

## What this produces

- 1920×1080 frame, ~10.5 s beat (13 s with hold): page at 1.0× → push to 2.28× → hold.
- Left page: drop cap paragraph; one sentence gets underlined with a pen.
- Right page: heading, 4 numbered steps; each step is highlighted in turn.
- Optional sound: one whoosh at each camera move, one marker click per highlight.

Read `references/layout.md` for the measurements and `references/motion.md` for the camera
math and timing. `templates/booklet-page.html` is a working component; start from it.

## Build

1. Copy the template into the project:

   ```bash
   cp templates/booklet-page.html <project>/compositions/components/
   ```

2. Replace the copy (title, kicker, columns, steps). Follow the copy contract below.
3. Keep exactly one `#bpr-left-mark` sentence and 3–5 `#bpr-steps li` — the timeline is
   driven by their measured positions.
4. Mount it from a scene or `index.html`; timing lives on the host:

   ```html
   <div id="booklet-page" data-composition-id="booklet-page"
        data-composition-src="compositions/components/booklet-page.html"
        data-start="0" data-duration="10.6"
        data-track-index="1" data-track-kind="graphics"
        data-width="1920" data-height="1080"></div>
   ```

5. `npm run check`, then `npx hyperframes snapshot --at 0,3.4,8.8` and look. The start
   frame must show the whole page; the end frame must frame the steps at ~2.3× with the
   pen inside the picture.

## Copy contract

This is a book, so the text rules are the point:

- Verbatim source, elisions marked with `…`. No invented words, no paraphrase.
- Normalise ligatures (`ﬁ→fi`, `ﬂ→fl`), keep real dashes and curly quotes.
- Two columns, ~10–12 lines each at 2.28×. More text is cut, not shrunk.
- One sentence per highlight on the left; short declarative list items on the right.
- Section headings are sentence case bold; the page title is uppercase, heavy, two lines max.

## Non-negotiables

- Page geometry stays `2112×2960` at `left:-96px; top:-40px`; it must bleed past the frame.
- `text-align: justify; hyphens: auto` on both columns, `font-size: 21px; line-height: 30px`.
- One camera direction only. Push in, never in and out.
- The pen leads the highlight; the camera never arrives before the pen does.
- Highlighter is `rgba(184,240,106,.42)` with a `#86c93c` bottom rule, `mix-blend-mode: multiply`.
- Grain, dust and vignette are part of the paper — keep them below 0.25 opacity.
- No `Date.now()`, no random, no infinite tweens: everything is a function of timeline time.

## Gotchas

- The build runs twice (`document.fonts.ready` re-registers the timeline) so char positions
  are measured with the real typeface. Do not replace that with a single call, or the pen
  drifts on line breaks.
- Char spans are created with `document.createElement` inside the template — that is
  layout measurement, not authored content. Keep the visible text in the HTML.
- Highlight targets must not contain a forced `<br>`; the pen travel branches on
  `|y difference| > 4` per character.
- The pen is drawn SVG (a marker), not an image, so it stays crisp at 2.28×.
- If the project is silent, delete the seven `<audio>` tags; they are optional.
