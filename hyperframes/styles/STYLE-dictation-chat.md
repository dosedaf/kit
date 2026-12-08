# Style — Dictation Chat UI (light canvas)

Extracted from `compositions/components/dictation-prompt.html` and
`compositions/components/post-dictation.html`. Use this guide for any new surface in the
same family (composer, chat, tool call, data card, sheet). It is a spec, not a mood: every
value below is the value in those files.

## When to use it

An agent/CLI product shot: a light, near-white canvas where a person talks to a model and
the model answers with a tool call and a data result. It reads as a crisp desktop app
recording, not a branded slide. No logo, no colour accents, no dark stage — contrast comes
from hairlines, weight and a single black button.

## Tokens

| Token | Value | Used for |
| --- | --- | --- |
| stage | `#f6f6f6` + two white radial washes | full-frame background |
| card | `#fdfdfd` | every bubble, card, sheet, tile |
| hairline | `#e7e7e7` (row rule `#ededed`, inner `#f2f2f2`) | 1px borders and dividers |
| ink | `#0e0e0e` | body copy and headings |
| ink-2 | `#2a2a2a` / `#3a3a3a` | chips, mono identifiers, icons |
| meta | `#6f6f6f` / `#707070` | labels, tool names, table meta |
| mute | `#8d8d8d` / `#ababab` | small icons, dots |
| fill | `#f4f4f4` / `#f2f2f2` | add button, file chip, icon tile |
| solid | `#111111` | send button only |
| ok | `#4f7a5c` | tool "done" status only |

Stage CSS (copy verbatim):

```css
background:
  radial-gradient(1200px 760px at 50% 34%, rgba(255,255,255,.85), rgba(255,255,255,0) 72%),
  radial-gradient(900px 620px at 78% 92%, rgba(255,255,255,.6), rgba(255,255,255,0) 70%),
  #f6f6f6;
```

Card shadow, two steps only:

```css
/* 1200px card / sheet */
box-shadow: 0 2px 8px rgba(0,0,0,.035), 0 18px 44px rgba(0,0,0,.04);
/* bubble / table card */
box-shadow: 0 2px 8px rgba(0,0,0,.035), 0 16px 40px rgba(0,0,0,.03);
```

Radii: `38` composer card, `34` bubble/sheet, `26` data card, `16`/`14` chips,
`11` icon tile, `10` table row, `5` PK badge, `50%` avatar/send.

## Type

Fonts resolve by name from the HyperFrames bundle: **Inter 500** for all prose,
**JetBrains Mono** for paths, tool names, table names, column names, types.
Never use a second sans. Never load a font file for this family.

| Role | Size / line | Tracking | Weight |
| --- | --- | --- | --- |
| Composer text | 35 / 1.4 | -0.012em | 500 |
| User bubble | 30 / 1.34 | -0.012em | 500 |
| Agent reply | 31 / 1.45 | -0.014em | 500 |
| Agent reply (second) | 29 / 1.4 | -0.014em | 500 |
| Tool name | 29 / 1 | -0.02em | mono |
| Path chip | 24 / 1 | -0.02em | mono 500 |
| Table name | 26 / 1 | -0.025em | mono |
| Column name | 23 / 1 | -0.02em | mono |
| Column type | 22 / 1 | -0.01em | mono |
| Meta label | 12–13 / 1 | 0.14–0.15em, uppercase | 500 |
| PK badge | 10 / 1 | 0.1em | Inter 700 |

## Layout

- Stage is 1920×1080; the card column is **1200px wide, horizontally centred**.
  Do not change the width between beats — the prompt box, chat and result cards all
  share it so cuts land on the same edges.
- Composer: `padding: 32px 38px 34px`, top row 56px, body gap 24px, text min-height 98px.
- Chat track: `left: 360px`, width 1200px, vertically centred by script
  (`top = round((1080 - track.offsetHeight) / 2)`).
- Tool call + result card indent **96px** inside the chat track; avatars 56px (48px on the
  second reply), 40px gap (48px on the second).
- Data card: header `22px 28px 20px`, 1px rule inset 28px, column rows 44px high with
  `margin: 0 16px`, `padding: 0 12px`. Column grids: schema card `1fr 340px`;
  result table `1fr 1fr 1.1fr 0.9fr` (price and quantity right-aligned, header included).
- Everything readable stays inside the 90% action-safe box.

## Motion

Durations are in seconds, on one paused timeline registered as
`window.__timelines["<composition-id>"]`.

| Beat | Recipe |
| --- | --- |
| Card / bubble in | `fromTo` `autoAlpha 0→1, y 14–18→0, scale .988–.99→1, filter blur(6–8px)→blur(0px)`, `0.4–0.58s`, `power3.out` |
| Avatar in | `autoAlpha 0→1, scale .8→1`, `0.25–0.3s`, `back.out(1.5–1.6)` |
| Row / line reveal | `autoAlpha 0→1, y 6→0`, `0.2s`, `power2.out`, `stagger 0.05` |
| Divider | `scaleX 0→1`, `0.3s`, `power2.inOut`, transform-origin `0 50%` |
| Button press | scale `1→.9` in `0.09s power2.in`, back out `0.32s back.out(2.6)` |
| Live indicator | 3 dots, opacity `.22→1`, y `0→-2`, `0.2s sine.inOut`, stagger `.08`, yoyo ×4 |
| Tool finishes | dots fade `0.16s`, name dims to `#6d6d6d`, green check `fromTo autoAlpha 0→1, x -4→0, blur(2px)→0`, `0.22s` |
| Camera (chat pan) | `perspective: 2200px` on the viewport, `rotationX 14`, `rotationY 10` on the track, keyframed `y`/`scale` per message, `0.5s back.out(1.25–1.6)` |

Rules: nothing loops forever, nothing moves after its beat, no `display`/`visibility`
tweens on the clip, no CSS `transform` on a GSAP-transformed node.

## Composition contract

- One file = one `<template>` with `<style>`, markup, `<script>`; root styled as `#root`
  with `data-composition-id`, `data-width="1920"`, `data-height="1080"`.
- Timing lives on the **host**, never in the component: no `data-start` / `data-duration`
  inside a component file.
- Editable copy is a variable: declare `data-composition-variables='[...]'` and mark nodes
  `data-var-text="id"`. Keep the default equal to the visible markup so the file reads
  correctly with no runtime.
- Table rows are plain HTML (`.pd-col-row`, `.rt-row`), not generated by script.
- The light stage is its own div so a scene can delete it and drop the card on other
  footage.
- Identifier prefix per component: `dp-` composer, `pd-` chat, `md-` sheet, `rt-` result
  table. Keep it — Studio ids and GSAP selectors must not collide when mounted together.

Mount snippet:

```html
<div id="result-table"
     data-composition-id="result-table"
     data-composition-src="compositions/components/result-table.html"
     data-start="0" data-duration="3.2"
     data-track-index="2" data-track-kind="graphics"
     data-width="1920" data-height="1080"></div>
```

## Do / Don't

- Do keep one idea per beat: composer, then reply + tool call, then the result.
- Do let the tool call be quieter than the answer (`#707070`, mono, 29px).
- Do use the green check for one status, never as a general accent.
- Don't add gradients, glows, brand colours, shadows larger than the two above, or
  rounded-3xl generic cards.
- Don't move or scale the 1200px column by a different amount between beats.
- Don't put captions or logos inside these cards — they are the subject, not the frame.

## Files

| File | Role |
| --- | --- |
| `compositions/components/dictation-prompt.html` | composer + live waveform |
| `compositions/components/post-dictation.html` | chat reply, tool call, schema card |
| `compositions/components/markdown-spec.html` | the `.md` sheet the agent reads |
| `compositions/components/result-table.html` | query result rows (new, reference impl) |
| `compositions/prompt-dictation.html` | two-beat demo mount |
| `compositions/dictation-style-demo.html` | three-beat demo: composer → chat → result |

## Verify

```bash
npm run check
npx hyperframes snapshot --at <seconds>
```

Read the frames before calling it done; a passing check does not show the look.

Known warnings, expected in this family: `text_below_floor` on table cells and meta labels
(22–23px mono, 12–13px caps) and `line_unread` on the chat beats. They come from reading
this as a UI capture, not full-frame type. Do not inflate the type to clear them — that
breaks the card rhythm the family is built on.
