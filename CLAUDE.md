# dennyryanto.github.io

Denny Ryanto's portfolio, served by GitHub Pages from the root of `main`: eleven `.html` pages with `img/`, `js/` and `stageshow/`.
All of it is **generated**: don't edit it by hand. The source is `design/next/`. From that folder:

    python3 pics.py            # only when a picture changed
    python3 build.py           # writes site/
    node tools/share.js        # only when the headline or the first scene changed: the picture for shared links
    python3 tools/check.py     # links, pictures, titles; "nothing found" is a pass
    python3 tools/golive.py    # copies site/ to the root; live once merged to main

Pages are in `design/next/pages/`, shared parts in `kit.py`, the landing in `design/mockups/worlds/moodboard/gen_landing.py`.
One typeface, Mona Sans. No accent colour, except the light on the AI tag. `denny-ryanto-resume.pdf` at the root is linked from every page: keep its name. `python3 design/resume/build.py` writes it.

The site before this one (one page, Archivo and Switzer, lime accent, easter eggs) is in git history at `0ab4804`; its sources are still in
`design/tools/`, `design/sections/` and `design/generative/`, and `design/AUDIT.md` describes both.

## Design decisions

Before any design or layout work, read `design/AUDIT.md`. It holds the design
audit findings, the agreed "section hero + expand to reveal" pattern, decisions
already made in review (toggle style, kept gold-seal animation, Background
expanded by default), open questions, and how the real site was built.

Mockups live in `design/mockups/`.

## The DR mark

Every picture made for a LinkedIn post carries the DR mark, once, small, in a corner. The files and the rules are in `design/brand/`.

## Stageshow demos

The looping product demos come from `design/stageshow/`. The built files the site uses are in `design/next/site/stageshow/`; how they load is in
`design/AUDIT.md` and `design/stageshow/README.md`. Needs `npm install --ignore-scripts` in `design/stageshow` once.
