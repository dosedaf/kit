# kit

My working library for making videos and interfaces: reusable HyperFrames components,
the style specs that govern them, and the agent skills I wrote. Everything here is a
**copy**, pulled from the projects where it was first built. `SOURCES.md` says where each
piece came from.

## Layout

```
hyperframes/
  components/   reusable HTML components (one <template> per file)
  demos/        mountable scenes that show the components working together
  styles/       the written spec for a visual family
  assets/       only the media the demos need (voice take, sfx)
skills/
  imported/     skills pulled from someone else's repo, kept verbatim
  created/      skills written (or adapted) here
SOURCES.md      provenance for every folder, and what was deliberately left out
```

## Using a component

1. Read the style spec it belongs to first — `hyperframes/styles/` — if there is one.
   It fixes tokens, type scale and motion so a new card cuts together with the old ones.
2. Copy the file into a HyperFrames project:

   ```bash
   cp hyperframes/components/result-table.html <project>/compositions/components/
   ```

3. Mount it from `index.html` or a scene. Timing always lives on the host, never in the
   component file:

   ```html
   <div id="result-table"
        data-composition-id="result-table"
        data-composition-src="compositions/components/result-table.html"
        data-start="0" data-duration="3.2"
        data-track-index="2" data-track-kind="graphics"
        data-width="1920" data-height="1080"></div>
   ```

4. Editable copy is a variable (`data-composition-variables`) — set it per mount with
   `data-variable-values` or in the Studio Variables panel.
5. Verify:

   ```bash
   npm run check
   npx hyperframes snapshot --at <seconds>
   ```

   Read the frames. A passing check is not a look.

## Using a skill

Copy the folder into the skills directory the agent reads:

```bash
cp -r skills/created/socratic <project>/.opencode/skills/   # one project
cp -r skills/imported/deslop ~/.config/opencode/skills/     # every project (OpenCode)
```

`imported/` is other people's work — treat it as read-only, reinstall from upstream when it
changes. `created/` is ours — edit it here and copy back.

## Conventions

- One component = one file, one `<template>`, one paused timeline registered as
  `window.__timelines["<data-composition-id>"]`.
- Stage/background is its own div so a scene can drop the card on other footage.
- Ids are prefixed per component (`dp-`, `pd-`, `rt-`, `md-`) so two mounts never collide.
- Asset paths are project-relative (`assets/...`), no leading slash.
- Style specs are truth: if you change a token in a component, change the spec with it.
- This is a one-way copy by default. Fix a bug here, then copy it back into the project
  (or the next film inherits the old version).

## Status

No remote yet. `git log` is the history; `SOURCES.md` is the map.
