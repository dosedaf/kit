# HyperFrames blocks

Reusable scenes and components for HyperFrames (HTML → MP4). Each file is a single
`<template>` with its own styles, markup and paused GSAP timeline; timing comes from
whatever mounts it.

## The dictation family

The light UI family. Read `styles/STYLE-dictation-chat.md` before changing any of them —
it holds the tokens, the shared 1200px column, the type scale and the motion recipes.

| Component | What it is | Default mount |
| --- | --- | --- |
| `dictation-prompt.html` | AI composer box, live waveform, words land on the take | 4.0s |
| `post-dictation.html` | chat reply → tool call → schema card, slow camera pan | 2.5s |
| `result-table.html` | query rows for the same table | 3.2s |
| `markdown-spec.html` | the `.md` sheet the agent reads (plus `-a` `-b` `-c` layouts) | 4.6s |
| `prompt-chat.html` | longer chat variant (32 KB, adventureworks build) | — |
| `dim-fact-catalog.html` | dimension/fact catalog card | — |

Helpers: `light-stage.html` (the `#f6f6f6` stage), `white-wash.html` (transition wash),
`grain-overlay.html` (installed registry grain block).

## Demos

Mount one of these in a project's `index.html` to see the family play straight through.

| Demo | Beats |
| --- | --- |
| `demos/dictation-style-demo.html` | composer → chat → result rows, 9.6s |
| `demos/prompt-dictation.html` | composer + the voice take → chat, 6.5s |
| `demos/post-dictation-demo.html` | chat only, 3.7s |
| `demos/markdown-spec-demo.html` | the three sheet layouts, 13.8s |

```html
<div id="dictation-style-demo" data-composition-id="dictation-style-demo"
     data-composition-src="compositions/dictation-style-demo.html"
     data-start="0" data-duration="9.6"
     data-track-index="1" data-track-kind="graphics"
     data-width="1920" data-height="1080"></div>
```

The demos expect the components at `compositions/components/` and media at `assets/`
inside the target project:

```bash
cp hyperframes/components/*.html <project>/compositions/components/
cp hyperframes/demos/*.html <project>/compositions/
cp -r hyperframes/assets/. <project>/assets/
```

## Variants

`components/variants/adventureworks/` holds the newer adventureworks edits of the composer
and chat: the composer surface morphs into the chat bubble and the chat holds its first
bubble 1.2s longer (3.7s beat). They are tuned to that film's timing, so the canonical
copies above stay the ones the style spec and the demos were built against. Copy a variant
over the canonical file only if you want that cut.

## Contract reminders

- Timing lives on the host; a component file has no `data-start` / `data-duration`.
- Register one paused timeline per composition: `window.__timelines["<id>"] = tl`.
- Editable copy is a variable (`data-composition-variables` + `data-var-text`).
- No `Date.now()`, `Math.random()`, network fetches, or infinite repeats.
- Asset paths are project-relative (`assets/...`).
- Always `npm run check` and look at `npx hyperframes snapshot --at <seconds>`.
