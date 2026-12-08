# Motion — booklet page

One camera push, one highlighter pass, one hold. Everything is measured from the DOM
after fonts load, so the pen lands on glyphs instead of guessed coordinates.

## Camera math

```js
const CAM_CX = 960, CAM_CY = 540;   // frame centre
const ZOOM   = 2.28;                // end magnification
const SHIFT_X = 60;                 // end composition nudge right (steps only)

// target = a point in page space
x = -(target.x - CAM_CX) * ZOOM + SHIFT_X;
y = -(target.y - CAM_CY) * ZOOM;
```

Two targets:

1. **Left sentence** — the column is centred horizontally, the sentence vertically:
   `x` from the left column's centre (`PAGE_LEFT + col.offsetLeft + width/2`), `y` from
   the highlighted characters' bounding box, no shift. Centring the *sentence* instead
   pushes the column's edge out of frame at 2.28× (the column is 1838px at that zoom).
2. **Right steps block** — from the `h2` top to the last `li` bottom, centred, `SHIFT_X`
   applied so the list sits slightly right of centre.

Character points (page space):

```js
x = PAGE_LEFT + (r.left - pageRect.left) + r.width / 2;
y = PAGE_TOP  + (r.top  - pageRect.top)  + r.height * 0.82;
```

`PAGE_LEFT = -96`, `PAGE_TOP = -40` — the page's offset, not its padding.

Pen position is the point minus its nib offset: `x - 16, y - 56`.

## Timeline

| Time | Beat |
| --- | --- |
| 0.00 | camera at `x:0, y:0, scale:1` — whole page, title readable in frame 0 |
| 0.85 | camera → left sentence, `scale 2.28`, **1.4 s**, `power2.inOut` |
| 0.95 | page `blur(1.4px)`, 0.6 s `power1.in`; back to `blur(0)`, 0.6 s `power2.out` at 1.6 |
| 1.90 | pen enters from `x+1000` to first char, 0.9 s `power2.inOut` |
| 2.80 | left sentence: per char highlight `0.1 s`, step `0.022 s`; on a line break pen travels `0.4 s` and the clock advances `0.45 s` |
| 5.20 | pen → first step char, 1.5 s `power2.inOut` |
| 5.40 | camera → steps block, `scale 2.28`, 1.3 s `power2.inOut` |
| 6.80 | steps: pen travels `0.3 s` between items, `0.35 s` gap, chars `0.022 s` each |
| ~10.4 | last highlight lands; hold the end frame |

The blur dip covers the push so type does not smear while scaling. It is a `filter` on
`#bpr-page`, not on the camera.

## Pacing rules

- Push duration scales with distance, not with a fixed 0.5 s: 1.3–1.4 s for a 2.28× move.
- Highlight step `0.022 s` ≈ 45 chars/s. Below `0.015` it reads as a wipe; above `0.03`
  it reads as a slideshow.
- A line break is the only place the pen slows (`0.4 s` travel). Inside a line it snaps.
- The camera move starts 0.2 s after the pen starts moving, so the eye follows the pen.
- No easing on highlights (`ease: "none"`), all easing on travel.

## Sound (optional)

| Cue | Sample | Time | Settings |
| --- | --- | --- | --- |
| push in | paper whoosh | 1.00 | 0.57 s, vol .50, fade-out .12 |
| truck to steps | same whoosh | 5.40 | 0.57 s, rate .85, vol .40, fade-out .15 |
| each highlight | marker click | 2.50, 6.80, 7.766, 8.512, 9.39 | 0.4 s, rate 1.45, vol .32 |

All on one audio track under the picture. `assets/sfx/bpr-whoosh.mp3` and
`assets/sfx/bpr-marker.mp3` ship with this skill; drop the `<audio>` tags for a silent cut.

## Rebuild gotcha

```js
window.__timelines["booklet-page"] = build();
document.fonts.ready.then(() => { window.__timelines["booklet-page"] = build(); });
```

`build()` removes previously built highlight spans and re-measures. Without the second
call the measuring pass runs on fallback metrics and every pen target is off by a few
pixels per line — visible at 2.28×.
