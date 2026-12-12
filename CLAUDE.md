# dennyryanto.github.io

Denny Ryanto's portfolio, served by GitHub Pages from `index.html` and `assets/`.
Both are **generated**: don't edit them by hand. Change the content or layout in
`design/tools/build_hifi.py` and `design/tools/hifi_shell.html`, or the
signature visuals in `design/generative/stack.js`, then rebuild with
`build_hifi.py` and `build_site.py` (steps in the technical notes of
`design/AUDIT.md`). The old single-file bundle the content was taken from is kept
at `design/source/legacy-index.html`.

Type and grid: a pair, Archivo expanded (wdth 125, weight 800; `--head` plus `font-stretch: 125%`) for headings, big numbers and the wordmark and Switzer for everything else (drawings
included; an arrows-only font, Mk Arrows, follows them); sentence-case labels, and a twelve-column grid with a
hanging label column. A new label spelled in capitals in a capture or section file needs an entry in `SAY`
(`build_hifi.py`). See "Swiss build" in `design/AUDIT.md`.
The hi-fi preview is one artifact updated in place ("Portfolio Hi-Fi", link and steps in the same section): publish
new iterations there, don't create another.

Colours: sources use the lime accent; `design/tools/theme.py` swaps it for the
site's current accent when both build scripts write their output. Change the
accent there, not in the sources.

Link previews (LinkedIn, Slack, X) use `assets/og-image.png`, rendered from the built
page by `node design/tools/og_image.js`; re-run it after `build_site.py` when the
headline or the key numbers change.
`node design/tools/og_image.js video out.mp4` renders the same card as a 10s video for
LinkedIn posts (build-in, spinning seals, the AI aura turning on the edge); it is not part of the
site. The still shows the same aura, held at one angle.

## Design decisions

Before any design or layout work, read `design/AUDIT.md`. It holds the design
audit findings, the agreed "section hero + expand to reveal" pattern, decisions
already made in review (toggle style, kept gold-seal animation, Background
expanded by default), open questions, and how the real site was built.

Mockups live in `design/mockups/`; tooling to unpack the old bundle, grab its
sections and rebuild the hi-fi and the site lives in `design/tools/`.

Each case hero carries a strip of real screens, captured from the built page by `design/tools/hero_shots.js` into
`design/images/hero/` and placed by the `PEEK` table in `build_hifi.py`. Re-capture a screen when its demo or mock-up
changes; see "Design review, December 2026" in `design/AUDIT.md`.

## Stageshow demos

Five mock-ups on the site are looping React demos from `design/stageshow/` (LinkAja routing chat and home screen, Komunal shipped
flow, the decision desk, Chrona). Edit them there, not in `index.html`; `build_hifi.py` places them and `build_site.py` bundles them
into `assets/stageshow/`. Needs `npm install --ignore-scripts` in `design/stageshow` once. How they load, what was decided and the
rebuild steps are in `design/AUDIT.md` ("Stageshow demos in the site") and `design/stageshow/README.md`.
