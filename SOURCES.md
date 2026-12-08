# Sources

Every folder here is a copy. The pulled-from path is listed so a future change can be
compared, and so the original project is never mistaken for the source of truth.

Copied 2026-12-08.

## HyperFrames components

`/home/yoda/edit/hyperframe` and `/home/yoda/edit/adventureworks` both grew the same
dictation family. The canonical kit copy is the one the style spec and the demos were
built against (`hyperframe`); the newer `adventureworks` edits are kept under
`components/variants/` so that cut is not lost.

| kit file | copied from | note |
| --- | --- | --- |
| `hyperframes/components/dictation-prompt.html` | `edit/hyperframe/compositions/components/` (15:18) | what the style doc and demos use |
| `hyperframes/components/post-dictation.html` | `edit/hyperframe/compositions/components/` (16:48) | 2.5s chat beat |
| `hyperframes/components/variants/adventureworks/dictation-prompt.html` | `edit/adventureworks/compositions/components/` (17:45) | newer: card surface morphs into the chat bubble |
| `hyperframes/components/variants/adventureworks/post-dictation.html` | `edit/adventureworks/compositions/components/` (17:26) | newer: first bubble held 1.2s, 3.7s beat |
| `hyperframes/components/prompt-chat.html` | `edit/adventureworks/compositions/components/` | chat variant, 32 KB |
| `hyperframes/components/dim-fact-catalog.html` | `edit/adventureworks/compositions/components/` | dimension/fact catalog card |
| `hyperframes/components/light-stage.html` | `edit/adventureworks/compositions/components/` | stage helper |
| `hyperframes/components/white-wash.html` | `edit/adventureworks/compositions/components/` | transition wash |
| `hyperframes/components/markdown-spec.html` | `edit/hyperframe/compositions/components/` | plus `-a`, `-b`, `-c` layout variants |
| `hyperframes/components/result-table.html` | `edit/hyperframe/compositions/components/` | new in this kit session; reference impl for `styles/STYLE-dictation-chat.md` |
| `hyperframes/components/grain-overlay.html` | `edit/hyperframe/compositions/components/` | installed registry block |
| `hyperframes/demos/*` | `edit/hyperframe/compositions/` | `dictation-style-demo` also new this session |
| `hyperframes/styles/STYLE-dictation-chat.md` | `edit/hyperframe/` | written from `dictation-prompt` + `post-dictation` |
| `hyperframes/assets/audio/dictation-take-v3.wav` | `edit/hyperframe/assets/audio/` | used by `demos/prompt-dictation.html` (342 KB) |
| `hyperframes/assets/sfx/bpr-*.mp3` | `edit/hyperframe/assets/audio/` | used by the book-page demos (18 KB each) |

Not copied on purpose:

- Film-specific scenes (`s1`–`s5`, `book-page-reveal`, `star-schema`, `star-schema-demo`).
  They are content for one film, not reusable blocks.
- Renders, thumbnails, waveform caches, `.hyperframes/` state, `node_modules`, `.venv`.
- Large mix/bed audio (11 MB each). Pull from the project when needed.

## Skills

Two buckets, by origin:

- `skills/imported/` — someone else's work, copied verbatim. Reinstall from upstream when it
  changes; do not edit in place.
- `skills/created/` — written here, or an imported skill adapted until it no longer tracks
  upstream. Ours to edit.

Classification evidence: `projects/jobseek/skills-lock.json` names its GitHub sources, and
`git log -- .opencode/skills` shows the jobseek set arrived in one commit,
`694857c chore: import prototype, data, and pstack skills`. The Feynman pair carries its
own author metadata. Skills with neither a lock entry nor an import commit, added in a
normal feature commit, count as created.

### imported (14)

| kit skill | copied from | upstream |
| --- | --- | --- |
| `grilling`, `grill-me` | `projects/jobseek/.agents/skills/` | `mattpocock/skills` (per lock file) |
| `feynman-perspective` | `ta/skills/` | `alchaincyf/feynman-skill` (MIT) |
| `babysit`, `deslop`, `fix-ci`, `fix-merge-conflicts`, `get-pr-comments`, `make-pr-easy-to-review`, `what-did-i-get-done`, `principle-encode-lessons-in-structure`, `principle-fix-root-causes`, `principle-subtract-before-you-add`, `principle-type-system-discipline` | `projects/jobseek/.opencode/skills/` | imported as the "pstack" set, no upstream field |

### created (4)

| kit skill | copied from | note |
| --- | --- | --- |
| `socratic` | `projects/modelling/.opencode/skills/` | written for dimensional-modelling decisions |
| `feynman-tutor` | `ta/skills/` | derived from the Feynman material, author field says "adapted for local use" |
| `booklet-page` | `edit/hyperframe/compositions/book-page-reveal.html` | written from the Kimball booklet scene: page geometry, camera math, pen/highlighter pass, copy contract |
| `booklet-print` | `ta/p3/pra-thesis/layout.md` + the 2026-12-08 print run | A5 saddle-stitch imposition on A4: pad to /4, front/back formula, 180° backs, `lp` commands; script needs only poppler + Pillow |

Move a folder between the two if the classification is wrong for how you use it — that is
the only edit needed, the layout carries no build step.

## Adding something new

1. Copy the file/folder in, keep its name.
2. Add a row here: kit path, origin path, date, and why it is worth keeping.
3. If it replaces an older copy, say which one it supersedes.
4. Commit both in one commit.
