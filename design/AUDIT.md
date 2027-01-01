# Portfolio design audit and redesign plan

Started 2026-10-09. **Status: built (2026-10-12), not yet pushed.** The
redesign is now the real site: `index.html` plus `assets/`, generated from the
live content (see [The real site](#the-real-site-2026-10-12)). The old bundle
is kept as `design/source/legacy-index.html`, which the grab tools read.

Live mockups (claude.ai artifacts, private to the owner):

- Wireframe: https://claude.ai/artifact/EHgn5hkwDuf3Y3MRPdvVCB
  (local copy: `design/mockups/wireframe.html`)
- Hi-fi, now the whole page with every drawer filled: https://claude.ai/artifact/DtpefKiKyb54R7UGPayvgr
  (no local copy any more: the hi-fi is the same assembly as `index.html`,
  with its images inlined)

The wireframe's local copy is an artifact body without a `<!doctype>`/`<head>`
wrapper. It renders fine in a browser, in quirks mode.

## The problem

The site reads as dense. Every section is shown at full depth, so nothing
stands out and the page is very long.

Measured on the live `index.html` (2026-10-09):

| | Desktop 1440×900 | Mobile 390×844 |
|---|---|---|
| Total length | 22 screens | 40 screens |
| Work starts | screen 2 | screen 3.5 |
| Lab starts | screen 13 | screen 25 |
| Contact starts | screen 21 | screen 39 |
| Text elements under 12px | 309 | 312 |
| Small mono labels | 209 | 209 |

Section heights, in screens (desktop / mobile): Komunal 1.8 / 3.8 · AI practice
2.4 / 5.9 · LinkAja 3.6 / 6.7 · Executive & Board 3.3 / 5.2 · Lab e-ink 2.0 / 3.9
· Lab Garmin cockpit **5.0 / 6.7** · Earlier work + Clients + Career +
Capabilities 1.7 / 3.4 combined.

## Findings

1. **Every case has the same anatomy, all fully expanded**: eyebrow, H2, 3–4
   bullets, a 2×2 stat grid, then 2–6 full visuals. A skimming reader can't
   tell the summary from the detail.
2. **Bullets and stat tiles repeat each other.** For example, Komunal's
   "weeks → days", "1 system", "+12 pts" and "ISO/OJK" each appear as a bullet,
   as a tile, and again in the diagrams.
3. **Headline numbers repeat across the page**: −80% four times (stat band,
   LinkAja H2, chart, ideogram); 70M+ three times; ~200K, 30+ and 150+ two or
   three times each; certifications three times (profile card, AI case,
   capabilities); career history three times (profile card "Before", case
   headers, Career band).
4. **Proportion is off.** The Garmin cockpit, a personal concept, is the longest
   section (5 screens) and outweighs LinkAja, the strongest paid result.
5. **The lime accent and small mono labels are everywhere**, so the accent no
   longer marks anything. Much small text sits at 50–60% opacity, which is hard
   to read on phones.
6. **The order is unclear.** It isn't chronological (Komunal 2024, Independent
   2025–, LinkAja 2021), and the hero's "measured in outcomes" claim leans on
   LinkAja's numbers, which sit third.
7. **Navigation only has Work / Lab / Contact.** There is no way to jump to a
   case, which matters more once cases collapse.
8. **The page ends in four thin bands** (Earlier work, Clients, Career,
   Capabilities), each with its own layout.
9. **"In short" mostly repeats the hero subhead.**
10. Separate issue: `index.html` is a 7.9MB single-file bundle that shows
    "Unpacking…" and needs JavaScript to render anything (slow first paint, poor
    link previews). Collapsing sections doesn't fix this.

## The agreed pattern: section hero + expand to reveal

Each section keeps a **hero** visible and puts the detail in a **drawer**
behind a toggle.

- **Hero layout** (same for every case): label line with company and dates;
  H2 on the left; one line of context and three numbers on the right; one
  signature visual full width underneath.
- **Drawer**: outcome bullets, diagrams, remaining device mockups. It ends with
  a centered "Close" control that collapses the case and returns to its top.
- **Toggle**, as iterated in wireframe comments:
  - no box, border or fill; centered text only
  - label in spaced all-caps (e.g. "READ THE CASE STUDY"), with a small caps
    meta line under it ("4 POINTS · 9 VISUALS")
  - in the hi-fi the label and chevron are **lime** (owner request, to make
    the control more obvious); hover lifts them to off-white; the meta line
    stays grey
  - a plain chevron (not an arrow) that gently bobs on a 1.8s loop; the
    label stays still (the idle pulse was tried and removed at the owner's
    request)
  - on open, the chevron **flips vertically** (scaleY over 0.5s), it does
    not rotate; the label swap is **synced to the flip**: the old label fades
    out while the chevron folds flat, "CLOSE" fades in as it unfolds (pure
    opacity, no movement); the meta line dims over the same 0.5s
  - reduced motion: no bob, instant swaps
- **Deep links**: `#linkaja` (or any case id) opens that case directly.
- **Stat band → case index**: four cells, each a headline number plus "NN
  Company ↓", that scroll to and open their case. On phones it is a 2×2 grid.
- **Profile card**: Experience, Now, Board, Certified. "Before" and "Focus"
  rows are dropped. **Keep the spinning gold seals** on the certificates (owner
  request); the certificates appear only here, not in the AI case or the
  Background chips.
- **"In short"** is folded into the hero subhead (first person).
- **Background section** merges Earlier work, Career and Capabilities. It
  **starts expanded** (owner request). The career timeline is its hero.
- **Clients & brands** (owner request, "don't be modest"): all 12 logos sit in
  an always-visible strip right under the case index, 6 per row on desktop and
  3 on phones, with no borders. They are no longer at the bottom of the page.
- **Type floor (F5)**: nothing smaller than 11px. Number labels under stats
  are sentence case at 13px, not tiny mono caps; mono is kept for dates,
  captions and the toggle. The wireframe meets this (it had 97 text items at
  10–10.5px before).
- **Garmin hero (F4)**: the 3D fan sits in the section hero at a fixed height
  and runs on a timer and clicks (see below). It is built in the wireframe
  as grey cards.

The wireframe's notes layer tags each design note with the finding it answers
(F1–F10) and ends with an "Audit coverage" table showing each finding's status.

Section plan:

| Section | Hero shows | Drawer holds |
|---|---|---|
| LinkAja | 70M+ users, ~72% automated, 4 ships; OPEX chart with the −80% callout | bullets (incl. Customer Champion Award), problem/fix ideogram, support model, intent-routing chat card, MyPaylater ×4 |
| Komunal | +12 pts, weeks → days, 1 system; deposit funnel chart | bullets, tooling migration, design system diagram, deposit volume, Deposito phones |
| Dash · Lumio | 30+ chains, ~200K/mo, 150+ locations; Dash ordering iPad | bullets, Captain app, back office, Lumio locations, Lumio CMS, governance cards |
| Independent / AI | MCP, 0→1, 1:1; Chrona phone | bullets, decision desk, Chrona features, habit loop, engine |
| Lab: e-ink | 24/7, 800×480, $0; nightstand photo | faces, architecture, deployment, shoe tracker |
| Lab: Garmin | the question + the 3D fan (see below) | close-ups, write-up |
| Clients & brands | all 12 logos, always visible, under the case index | (no drawer) |
| Background | career timeline | earlier work, capabilities, education (open by default) |

Estimated length with all sections collapsed: about 9 screens on desktop
(22 today) and about 10 on mobile (40 today).

## Signature visual language (proposal, 2026-10-11)

Board: https://claude.ai/artifact/NHRRxLpkyrSA2HU9GbQwCB
(local copy: `design/mockups/signature-visuals.html`)

The six hero visuals come from six different worlds:

| Hero | Stage | View | Accent | Frame |
|---|---|---|---|---|
| LinkAja OPEX chart | ink card | flat chart | lime | bordered card |
| Komunal funnel | navy card | flat chart | blue | bordered card |
| Dash ordering iPad | black | flat device | yellow | iPad bezel |
| Chrona phone | white | flat device | coral | iPhone bezel |
| E-ink panel | lifestyle photo | photograph | warm wood | none |
| Garmin cockpit | blue glass | 3D perspective | blue pointer | glass slab |

Proposed language, **A · Instrument glass** (recommended), taken from the
cockpit:

1. **One stage**: page ink with the cockpit's radial glow
   (`#1c222c → #12151a → #161511`), no cards or borders.
2. **One material**: bezel-less glass panes, 12–14px radius, 1px cool edge
   `rgba(190,210,235,.22)`, faint top sheen, long soft shadow. No
   phone/iPad/laptop frames.
3. **One camera**: perspective 1400px; front pane −6°; panes behind −24° at
   z −120 / −230px, brightness .8 / .66.
4. **One front pane** carries the story; up to two behind it. Only the front
   pane runs live animation.
5. **Brand inside, system outside**: LinkAja red, Dash yellow and Chrona coral
   stay inside their screens; outside them only ink, warm grey, and lime for
   the outcome.
6. **One chart grammar**: warm grey for steps or "before", lime for the
   outcome only, a graduated baseline, one callout number on the right (like
   LinkAja's −80%). Komunal's blue funnel is redrawn to match on the board.
7. **Screens, not scenes**: no lifestyle photos in heroes. The e-ink face is
   shown as a pane; the nightstand photo moves into the drawer.

Alternative **B · Flat specimen**: same stage, panes and rules, laid flat side
by side with no perspective. Calmer, less character.

Open: A or B; brand color only inside screens; photos out of heroes; still
panes now, timed fans later (still on hold).

Tooling: `design/tools/capture-signature-visuals.js` and
`capture-secondary-screens.js` grab the crops from the live site (serve the
repo on :8765); `build_signature_visuals.py` + `signature_visuals_shell.html`
build the board.

## Illustrated signature visuals (route 2, 2026-10-12)

A second route to a shared visual language: replace the hero screenshots with
illustrated visual analogues made by an image-generation agent. Brief:
`design/prompts/signature-visuals-agent-brief.md`.

Decisions from the interview:
- **Explore three directions first**: metaphor object, environment, and
  sculptural data. The LinkAja test round has 2 variants each, and then the
  chosen direction is rolled out to all six.
- **Style**: technical line art (engineering-plate monoline, unlabelled
  scales and leaders).
- **Colours**: flat site ink `#161511` background; lines `#d1cec8` /
  `#797772` / `#4d4c47`; exactly one lime `#c8f23c` element marking the
  outcome.
- **Exclusions**: no screens, UI, text or numbers, and no people.
- **Format**: 21:9 at 2560×1097, with the key subject inside a central 4:5
  mobile-safe area.
- **Tool-agnostic**, with notes for Midjourney, GPT image and Gemini.
- **The agent proposes the LinkAja metaphors itself.**

**Round 1 result (2026-10-12):** chosen **Direction C · Sculptural data,
variant 2**, a stepped flow-density cascade. Saved as
`design/signature-visuals/sv-linkaja-c-2.jpg`; it is the style master.

Checks on the master:
- **Passes:** the background is flat and matches `#161511` (within JPEG
  noise); lime covers 0.3% of the image; clean 30° isometric view; no text.
- **Fails, fixed in round 2:**
  - It's 1584×672 instead of 2560×1097.
  - The top leader lines come within 5% of the edge instead of 8%. (Leader
    lines were later removed from `sv3d.js` entirely.)
  - The lime sits outside the centred 4:5 area, so the mobile crop is set
    per image instead. The master's crop centre is about 73%.

Round 2 instructions: `design/prompts/signature-visuals-round-2.md`.

**In the hi-fi (2026-10-12):** the master now sits in the LinkAja hero as the
signature visual.
- **Placement and edges:** straight on the page ink with no frame. The
  JPEG's near-black ground is snapped to `#161511` and the edges are
  feathered, so no box shows.
- **Phone crop:** 4:5 at `object-position: 85%`, so the whole lime outflow
  stays in view.
- **Motion:** it wipes in left to right, following the flow, on first view.
- **Moved into the drawer:** the OPEX chart is now the first diagram there.
- **Hero numbers:** now −80% (lime, the outcome), 70M+ and ~72%.
- **Toggle:** updated to the agreed style (no box, caps, chevron bob and
  flip, crossfade, pulse).

`build_hifi.py` expects the master at `<workdir>/sv-master.jpg`.

### Round 2 review (2026-10-12)

All six round 2 images are in `design/signature-visuals/` (`sv-*-c*.jpg`),
each 1584×672.

| Case | Lime | Margins | Phone crop centre | Verdict |
|---|---|---|---|---|
| LinkAja r2 | 0.24% | ✓ | 66% | ✓ new style master |
| Komunal | 0.41% | bottom ~6% | 68% | ✓ |
| Dash · Lumio | 0.70%, a line | ✗ fills the frame | none fits | ✗ re-render |
| Independent | 0.24% | ✓ | 58% | ✓ |
| E-ink | 2.44% | ✓ | 74% | ⚠ lime too heavy |
| Cockpit | 0.03% | ✓ | 62% | ⚠ lime too light |

Target lime weight across the set: about 0.2–0.7% of the image. Round 3 fix
list: `design/prompts/signature-visuals-round-3.md`.

### Fallback: generated visuals (Measured Descent, 2026-10-12)

The owner's rule: if the agent's images are still unsatisfactory, make them
in code. Generator: `design/generative/measured-descent.html`, a p5.js
seeded heightfield drawn as a hidden-line isometric, plus its philosophy
`measured-descent.md`. Published at
https://claude.ai/artifact/GEK7WCrJjzUxNi2b3LN43S.

- **Cases:** Dash · Lumio, E-ink and Cockpit.
- **Output:** native 2560×1097 PNGs with the exact palette.
- **Line weights:** 3px primary, 1.5px secondary, 1.1px hatch.
- **Camera:** a 2:1-style dimetric, close to the masters.
- **Checks:** it measures the lime share and the phone crop centre, and
  reports whether the lime fits one 4:5 window.
- **Renders** (seed 12345) are in `design/signature-visuals/generated/`:

| Case | Lime | Phone crop centre |
|---|---|---|
| Dash · Lumio | 0.18% | 64% |
| E-ink | 0.64% | 67% |
| Cockpit | 0.14% | 62% |

- **Headless rendering:** `node design/generative/render.js <html> <local
  p5.min.js> <outdir> dash:12345 eink:12345 cockpit:12345`.
- **Style difference:** these are cleaner and sparser than the agent's
  drawings. If they replace only some images, the set mixes two levels of
  detail; generating all six would keep it uniform.

### Signature visuals as live code: `sv3d.js` (2026-10-12, current direction)

Owner's call: instead of images (from the agent or the PNG generator), draw
the signature visuals in code on the page, in 3D, turned gently by scroll
with GSAP.

- **Renderer:** `design/generative/sv3d.js`. It is a dependency-free canvas
  renderer, about 45KB raw and **14KB gzipped**. Each scene is a heightfield of
  columns plus a few loose boxes. A real 3D projection with a yaw camera
  draws them back to front by depth, and faces are filled with the page
  ink so hidden lines disappear. It adds hatched shadow faces, grooves that
  flow only downhill, one lime outcome, and unlabelled measurement lines
  (base dimensions and a vertical scale only; leader lines were removed in
  review as purposeless). It uses the exact palette, and line weights scale
  with the canvas width.
- **Each scene carries a piece of its own product** (review comment: the six
  "look all too similar"). The UI is drawn in neutral cream and grey line;
  lime stays the one outcome.
  - `linkaja`: ticket stacks on the intakes; the outflow ends at a standing
    chat screen.
  - `komunal`: a design-system sheet (swatches, buttons, toggle, type, cards)
    lies on the source block.
  - `dash`: round tables with chairs printed on the floor plate (Dash), and
    signage screens on the two tallest stations (Lumio).
  - `independent`: databases among the rough inputs; the lime slot ends at a
    decision card (confidence bar, approve and review buttons).
  - `eink`: the e-ink panel stands on the lime plate, with a 1-bit dashboard.
  - `cockpit`: an instrument face (gauge, scale with pointer, trend line) at
    the end of the ridge.
  - Primitives: `T.panel` (a standing or flat UI plate, depth-sorted with
    the terrain by its nearest edge), `T.decal` (marks printed on a cell top)
    and `T.cyl` (a database cylinder). They share a small op vocabulary:
    rect, circ, line, polyline, arc, radial ticks, scale ticks.
- **Scenes (all six):** `linkaja`, `komunal`, `dash`, `independent`,
  `eink`, `cockpit`.
- **Motion:** `SV3D.mount(canvas, {range: 10})` sets up a ScrollTrigger from
  `top bottom` to `bottom top` with `scrub: 0.6`. The yaw goes 35°→55°
  across the pass. It redraws only on scroll updates.
- **Lime reveal, once** (owner: "only needs to be animated once, not a
  continuous river, like an initial flow"). The first time a drawing is 45%
  in view, the lime fills its groove from source to outcome over 1.8s (the
  e-ink plate sweeps lime; the cockpit pin slides into place). Then the
  output's lime accent fades in over 0.5s and the loop ends for good.
  Reduced motion shows the finished state.
  - **Lime at every output** (owner's ask): LinkAja's chat answer bubble,
    Komunal's deposit-complete check (a new screen at the channel end),
    Dash's order-ticket ready bar (a new ticket at the spine end),
    Independent's approve button, the cockpit's gauge needle and pointer.
    E-ink's output is the lime plate itself. In panel ops, `L` (fill) and
    `Ls` (stroke) mark the accent.
  - How it stays cheap: on each angle change the drawing goes straight to
    the page, and only the box holding the lime and its output is cached
    twice (lit, and dimmed, where the dim copy redraws only cells inside
    that box). A frame copies the dim box, then the lit box through a clip
    that grows along the groove, so occlusion stays right. This adds about
    1ms to a scroll redraw.
- **Alternatives to the terraces** (owner: "still looks too familiar"):
  `design/mockups/signature-alternatives.html`, built from
  `design/generative/sv3d-alternatives.shell.html` with
  `sv3d-alts.js`. It shows LinkAja four ways: the current terrace, plus three
  new forms.
  - **A · Exploded layers** (recommended): the product's UI floats in
    layers (tickets → routing → chat), with a lime thread climbing to the
    answer.
  - **B · Circuit board:** intake chips, traces, and one lime trace into a
    lime connector.
  - **C · Floor plan** (runner-up): intake rooms, a hall of agent desks, and
    a lime route to self-service.
  - New engine pieces for these: `T.layer` (floating slabs with risers),
    thin `channel` traces, `T.noFurniture`, and `SV3D.define`.
  - Awaiting the owner's pick.
- **Loading cost:**
  - The scene initialises only when it comes within 300px of the screen.
  - Density is capped at 2×.
  - Reduced motion draws it once, still.
  - The frame fit is fixed across the whole swing, so the drawing never
    zooms or clips as it turns.
  - Measured at about 6–9ms per scroll redraw on desktop at 2× density
    (about 1ms of that is caching the lime box), and about 4ms on a
    phone-sized screen. An animation frame is two small image copies.
- **Phones:** the whole drawing re-fits a 4:3 canvas; nothing is cropped.
- **Review page:** `design/mockups/signature-visuals-3d.html`
  (https://claude.ai/artifact/6ryNCr4A5hHemwqWdGS4FQ). It is built from
  `design/generative/sv3d-review.shell.html` with `sv3d.js` inlined.
- **Hi-fi:** the LinkAja hero now uses `<canvas data-sv3d="linkaja">`
  instead of the image, so the page dropped from 330KB to 266KB.
  `build_hifi.py` inlines `sv3d.js` from `<workdir>/sv3d.js`.
- **For the live site:** load `sv3d.js` once, after GSAP, and add one canvas
  per hero. The agent's images and the PNG generator remain as references
  only.

### Exploded layers: `stack.js` (2026-10-12, chosen direction, iteration 2)

Owner's pick from the alternatives: A · Exploded layers. The terraces
(`sv3d.js`, the 3D review page) stay as they are.

- **Owner's brief:** no rotation. The build animates from the foundation
  layer to the final layer. Lime marks the decision made on each layer, and
  the decisions render on the final layer.
- **Iteration 1 (dropped):** four layers fanned up to the right, several
  candidates per layer, and dead ends dimmed to olive. Owner: it "keeps
  building to the right"; simplify the approach and the diagram.
- **Iteration 2 (current), simplified:**
  - Three identical slabs, stacked straight up and centred: where it
    started, where it was decided, the product.
  - Low camera (yaw 40°, elevation 26°) and gaps of 2.9 units, so the lower
    layers stay readable without any sideways drift.
  - Each lower layer lights one lime decision among neutral grey content.
    Its thread rises straight up, piercing the layer above with a lime dot.
  - Where it meets the top layer, the decision becomes solid lime UI.
  - No dimming, no hatching, no axis.
- **Renderer:** `design/generative/stack.js`. It is standalone and
  dependency-free (no GSAP), about 22KB raw and 7KB gzipped with all seven scenes.
  - Scenes are data: `w`, `d`, `gap`, `layers` (flat ops, optional blocks)
    and `picks` (`k`, `at`, `h`, `ops` on its own layer, `land` on the top
    layer).
  - Lock flicker (review comment: "flicker effect on locked/finalized
    decisions"). When a decision locks, and when it lands on the top layer,
    the lime strikes like a lamp: eight uneven on/off steps over 0.36s,
    then it holds. The pattern is a fixed table in `stack.js`, so every
    replay matches. Its thread climbs only once the lock holds.
  - Timeline: a layer every 0.95s (rise 0.45s, lock at +0.4s, flicker
    0.36s), threads climb 0.45s, and it is done in about 2.8s. Frames are full redraws (about 4ms
    in the headless test) only while building.
  - Plays once at 45% in view; reduced motion shows the finished stack.
    `mount()` returns `{ replay }`.
- **Built:**
  - LinkAja: tickets → intents → chat. The decisions land as the answer
    bubble and the quick reply.
  - Independent: sources → signals → decision card. The decisions land as
    the confidence bar and the approve button.
- **Platform-shaped stacks** (owner: "represent the work's platform: desktop,
  tablet, mobile"; "the final layer represents the final screen in a simple
  wireframe way"). Every slab takes the device's footprint (`DEVICE` in
  `stack.js`):
  - Mobile (4.6 × 9.4): LinkAja, Komunal (DepositoBPR), Chrona, Cockpit
    (Garmin Connect).
  - Tablet (9.2 × 6.9): Dash ordering.
  - Desktop (10 × 6.25): the decision desk.
  - E-ink panel (10.4 × 6.6): the 800 × 480 screen plus its bezel.

  The top layer gets the device's chrome (`chrome()`: phone notch, status
  marks and home bar; tablet camera; browser bar with three dots and an
  address field; double panel bezel). It shows the final screen as a
  simple wireframe, with image placeholders as crossed boxes (`img` op).
  Mobile stacks use a taller gap (3.4).
- **All six built** (owner: "build the other four cases in this style").
  Each is three layers; the two lower ones each lock one lime decision, and
  both land as lime UI on top:
  - `komunal`: design system (a shared component) → deposit funnel (the
    step that leaked) → deposit screen (lime button and progress).
  - `dash`: restaurant floor (a table) → menu (a dish) → order screen (lime
    send-to-kitchen bar and added item).
  - `eink`: data feeds (HRV) → the 1-bit layout's regions (today's
    suggestion) → Face 1 exactly as `garmin-daily-brief` renders it
    (owner: "doesn't represent how the final e-ink display looks; check the
    other repo"). That means: the inverted header band (date, weather, AQI,
    status chip), four metric cards (label, big number, bar, status), Today's
    suggestion, Recovery rows with pills, and footer stats with the synced
    chip. It is mapped pixel for pixel from the 800×480 renderer
    (`e-ink-display/server/renderer.py`, fixture `normal.json`) inside a
    TRMNL bezel. Lime lands on the HRV "balanced" pill and the suggestion
    title. Then simplified (owner: "the final layer looks too detailed
    compared to the others"): it now keeps only Face 1's skeleton at the
    density of the other final screens. That is the inverted header band
    with its two dividers, four cards (big number block + bar), the
    suggestion title and one line, three recovery lines and the footer
    rule. The `k` style draws ink marks inside the filled band.
  - `cockpit`: terrain (your position) → instruments (the reading that
    matters) → glass display (lime pointer on the strip and lime value).
- **Hi-fi now uses this style:** `design/mockups/hifi-opening-linkaja.html`
  (artifact DtpefKiKyb54R7UGPayvgr) shows the opening, LinkAja in full and
  heroes for the other five.
  - The other five are Komunal, Dash · Lumio (`#board`), Independent
    (`#ai`), the e-ink lab (`#lab`) and the cockpit lab (`#lab-ui`).
  - Each hero has its meta line, headline, sub, three stats, a stack canvas,
    and a toggle with a short "what I did" drawer (full drawers not mocked
    yet). Copy comes from the live site.
  - The toggle/drawer script now works per `.mk-case`, and the case index
    opens the matching section.
  - `build_hifi.py` inlines `stack.js` (the hi-fi no longer loads
    `sv3d.js`; the terraces live on their own review page).
- **Chrona too** (owner: "also tell the Chrona story"): `chrona` is your week
  (one free evening) → your circle's free time (where it overlaps) → the
  drafted plan (lime time and lime send button). In the hi-fi, the
  Independent section shows two stacks side by side (`.mk-sv-pair`, each
  21:18 with a mono caption: "Enterprise AI · data to decision" and
  "Featured · Chrona"); they stack vertically on phones. The sub now names
  both stories.
- **Review page:** `design/mockups/exploded-layers.html`, built from
  `design/generative/stack-review.shell.html` (LinkAja, Independent and
  Chrona).

### Wireframe v2: hi-fi decisions brought back (2026-10-12)

Owner: "get back to the wireframe mockup and implement the changes".

- **Signature visuals.** Every hero placeholder is now the live exploded-layer
  stack (`stack.js`, inlined between `/*STACK:BEGIN*/` and `/*STACK:END*/`;
  refresh with `python3 design/tools/inline_stack.py design/mockups/wireframe.html`).
  - It is drawn in the wireframe's own greys via the new `palette` option
    (paper, ink-2, ink-3). Decisions are solid ink here, lime in the hi-fi.
  - It follows light/dark and redraws on a theme change (`redraw()`).
  - Independent shows the decision-desk and Chrona stacks side by side.
  - New note 11 explains the system.
- **What the stacks displaced moves into the drawers.** The LinkAja OPEX
  chart, the Komunal funnel chart and the e-ink nightstand photo each become
  a drawer visual.
- **Cockpit:** its hero is a stack like every other section. The 3D fan of
  screens moves to the top of its drawer and still autoplays while on screen.
  Note 5 and the F4 audit row are updated. This reverses where the fan
  sat in v1, so it is up for review.
- Page length: about 11.5 window heights collapsed at 1440 × 900.
- **Clean heroes** (owner: "keep the metrics folded inside the case study;
  make the signature section clean with a brief description of what it's
  about"). Each hero is now the headline, one line on what the work is about,
  and the stack. The three key numbers open the drawer as a "Key numbers"
  block, and the toggle meta counts them. This also settles F3's duplicate
  numbers: the case index is the only place a headline number shows before
  a drawer opens.
- **Same changes in the hi-fi** (owner: "apply the same changes to the
  hifi"):
  - The case index drops its logos (LinkAja, DepositoBPR and Dash marks),
    keeping the number, its label and the "01 Linkaja ↓" link line.
  - Every hero is the headline, one line and the stack.
  - The three stats open each drawer under a "Key numbers" eyebrow, and the
    toggle meta counts them.
  - Page size: 266KB → 209KB, since the embedded logo images are gone.
- **Quieter case index with context** (hi-fi; owner: "too conspicuous, trim
  it and add more context"). Changes from the old lime-number band:
  - Numbers drop from 58–84px lime to 30–40px off-white. Lime stays only
    on the case number ("01").
  - Each cell leads with "01 LinkAja ↓", then the number, what it
    measures, and one sentence of context.
  - A small heading reads "Selected work · four outcomes".
  - Padding is tighter: the band is about 236px tall at 1440px.
  - It is two by two below 1000px.
  - It now uses its own CSS instead of the live site's stat-band rules.
- **Compact split heroes, alternating sides** (hi-fi; owner: "more compact:
  description under the title, diagrams inline, the expand button under the
  description; alternate sides for a more dynamic layout; Independent keeps
  its layout").
  - Each hero is a two-column grid (5 : 7). One column holds the title,
    description and the toggle (left-aligned, chevron beside the label,
    meta under it). The other holds the stack at 5:4.
  - The sides alternate: LinkAja text-left, Komunal right, Dash left,
    e-ink right, cockpit left (`.mk-split` / `.flip`, `split_hero()` in
    `build_hifi.py`).
  - Independent keeps its full-width two-stack layout.
  - A section is about 746px tall at 1440 × 900.
  - Below 900px it stacks as title, description, stack, then toggle.
- **Wireframe synced** (owner: "apply the same changes to the
  wireframe"). It gets the same quieter case index:
  - a "Selected work · four outcomes" heading;
  - each cell reads "01 LinkAja ↓", then the number at 26–34px, its label
    and one line of context;
  - the case numbers re-number with the By impact / By date toggle.

  It also gets the same compact split heroes (`.case-split`, `.flip`):
  - The sides alternate in reading order, recomputed whenever the order
    changes.
  - Independent's two-up hero sits outside the alternation, so the
    sequence matches the hi-fi: L R L (pair) R L.
  - Notes 4 and 7 are updated.
  - Collapsed length is about 11.2 screens at 1440 × 900.
- **Hi-fi: clients strip and the cockpit fan** (owner: "I didn't see the
  clients & brands section in the hi-fi"; "build the Garmin glass cockpit
  fan").
  - Clients & brands sits right under the case index, as in the wireframe.
    It shows the 12 live-site logos with a heading and a one-line sub, on
    borderless tiles, 6/4/3 columns. Every logo is rendered as one light
    mark (`brightness(0) invert(1)`), so dark and light originals read the
    same. Rainbow's logo carries its own background, so it shows as a light
    box.
  - The cockpit drawer opens with "The screens": the fan of the four real
    concept screens (780×1688), stacked in depth.
    - The front screen swipes off and rejoins at the back every 4.5s, only
      while the fan is on screen.
    - It pauses on hover or focus and steps with the lime ticks, arrow keys,
      a swipe or a click.
    - The caption shows "01 / 04", the title and one line.
    - Reduced motion turns autoplay off.
  - Below the fan, "The instrument craft, up close" shows the three
    close-ups with captions. The toggle meta reads "4 screens · 3 close-ups
    · 3 numbers".
  - The assets are grabbed from the live site into `hifi/clients.html` and
    `hifi/labui.html` (data URIs). The page is now about 1MB, mostly those
    screens and logos.
- **Toggle back at the bottom, read time only** (hi-fi; owner: "put this
  back at the bottom of each section; just show the read time").
  - The toggle sits centred under the split hero again; the hero itself is
    one row (text beside the diagram).
  - Its meta line is only the read time, measured on the live site's full
    sections (words at 230 a minute, plus a little per image and diagram):
    LinkAja 3, Komunal 2, Dash · Lumio 4, Independent 2, e-ink 2,
    cockpit 2 min (`READ` in `build_hifi.py`).
- **Opening scrolls you in** (owner: "clicking read doesn't scroll"). Opening
  a drawer glides the toggle up under the top bar, so the drawer fills the
  view; with reduced motion it jumps instead. This applies to the hi-fi and
  the wireframe.
- **Turnable stacks** (owner: "let the user interact with the diagrams,
  limited to a constrained amount of left, right, up, down rotation").
  `stack.js` adds a `turnable()` behaviour to every mounted stack, in the
  hi-fi, the wireframe and the review page:
  - Dragging turns it up to ±18° left/right and tilts it 10° down to 16°
    up, clamped in `Renderer.view()`. Arrow keys do the same when the
    canvas has focus.
  - The stack follows the pointer, not a mirror of it (owner: "don't
    mirror/reverse the user's dragging gesture"): dragging right swings
    the near edge right, dragging down brings it down. Arrow keys match.
  - Letting go eases it back to rest over 0.7s; with reduced motion it
    stays where it was left.
  - The frame is fitted over the whole allowed range, so turning never
    zooms or clips.
  - Touch keeps vertical page scrolling (`touch-action: pan-y`), so on
    phones horizontal drags turn it.
  - The build animation and the turn combine: it can be turned while it
    builds.
  - Options: `turn: { yaw, up, down }`, or `interactive: false` to switch
    it off.
- **One "What I did" list** (owner: "audit the what I did section, it
  seems to have a different approach on the bullets"). LinkAja kept the
  live site's markup: two columns, lime dashes, 15px. The other cases used
  a plain one-column disc list at 16px. Every case now renders through
  `did_html()` in `build_hifi.py` as one `.mk-list`: two columns on wide
  screens and one on phones, at 16px, with grey dash markers. The dashes
  are no longer lime, because lime marks outcomes only. The wireframe
  already used one placeholder for every case.
- **Cockpit drawer balanced** (owner: the fan "veered to the left, left
  heavy"; the close-ups need "more space between the screens, and zoom out
  a bit").
  - The fan's cards used a fixed `left: 14%`, so the group sat 173px from
    the left edge and 461px from the right. `centre()` in the shell now
    lays the fan out at rest, measures it and shifts the cards so the
    whole group is centred. It runs on load and on resize. The
    perspective origin moves with the cards (it stays 60% across the
    front card), so the fan keeps its shape.
  - The three close-ups are capped at 300px wide (280px on phones) and
    centred in their columns, with 56px between them instead of 16px.
  - The wireframe has the same three changes:
    - its fan uses the same `centre()`;
    - the close-up placeholders are portrait, capped at 300px and spaced
      56px apart;
    - every case's "Outcome bullets" placeholder is now a two-column
      "What I did" dash list, like the hi-fi.
- **Key numbers redesigned** (owner: "anemic and left-aligned on desktop;
  center them and come up with another design"). Both mockups now use a
  centred, full-width band with a rule above and below. It has three equal
  columns divided by vertical rules, and each column has:
  - the number, large (hi-fi 44–68px, the lead one lime; wireframe
    36–52px);
  - its label in mono;
  - one line of context (`CONTEXT` in `build_hifi.py`; the third stat
    field in the wireframe).

  The band stacks into rows below 700px.

## The real site (2026-10-12)

The owner asked to "build the real thing" once the wireframe and hi-fi were in
sync. `index.html` is no longer a bundler export. It is a static page
generated from the live site's own content, laid out as the hi-fi.

What it is:

- **Every drawer is filled with the live case content.** The mockups had stub
  drawers. Each drawer now has the key numbers, "What I did", and then the
  live section's own blocks:

  | Case | Live blocks in the drawer |
  |---|---|
  | Komunal | tooling migration, design system, deposit funnel and volume, Deposito phones |
  | Dash · Lumio | the Dash table app, the captain app and back office, the Lumio network and CMS, governance |
  | Independent | the decision desk, Chrona with its habit loop and engine |
  | e-ink lab | the faces, architecture, deployment, shoe tracker |
  | Garmin cockpit | the fan, "The question" write-up, the close-ups and the not-affiliated note |

  - The Dash table app used to bleed past the page edge; inside the drawer it
    sits in the column.
- **The Background section.** The career timeline is the hero, and it starts
  open with:
  - earlier work;
  - capabilities;
  - the degree (the certificates stay in the profile card only).

  "Let's talk" closes the page.
- **Type floor (F5) enforced in the build.** Any inline or stylesheet font
  size under 11px is lifted to 11px (161 elements). Text drawn inside SVG
  diagrams is left alone, since it scales with the drawing. Measured: no
  visible text under 11px outside SVG.
- **No runtime (F10).** Plain HTML and CSS, with images as files in
  `assets/img/` (named by content hash). It uses:
  - GSAP 3.15 from `assets/js/` (the site's own copy, not a CDN);
  - `assets/js/stack.js`.
- **Works without JavaScript.** A `<noscript>` rule shows every drawer open
  and hides the toggles. With JavaScript, closed drawers are made `inert` at
  load (not in the markup), so the content is never unreachable.
- **Lazy images.** Every image except the headshot loads as it nears the view.

Measured against the old bundle:

| | Old `index.html` | New site |
|---|---|---|
| First load | 7.9MB, one file | about 586KB |
| Length, desktop | 22 screens | 9.3 screens, collapsed |
| Length, phone | 40 screens | 12.5 screens, collapsed |

Checked:

- no console errors and no failed requests;
- deep links such as `#lab` open their case;
- the toggles open and scroll;
- no horizontal overflow at 390px or 1440px.

How to rebuild (see the technical notes): grab, then `build_hifi.py`, then
`build_site.py`.

Review round on the full hi-fi (2026-10-12), applied to the site and the
wireframe:

- **Stacks build one at a time, on arrival** (owner: "start playing when the
  user arrives at the section, don't execute the animation simultaneously").
  - A stack starts once 75% of it is on screen, or once it fills 60% of a
    short screen. Before, it started at 45%.
  - A page-wide queue in `stack.js` lets only one stack build at a time.
  - A queued stack the reader has scrolled away from gives up its turn and
    builds when they come back.
  - The Independent pair builds left, then right.
  - The canvas exposes `data-stack-state` (`waiting`, `playing`, `done`) for
    tests.
- **Cockpit close-ups keep the live isometric tiles** (owner: "retain the
  isometric thumbnails just like on the live site"). The drawer uses the live
  `gx-grid` markup and CSS: each screen is tilted as a slab and cropped in a
  4:5 frame. The gaps are 40px, keeping the earlier "more space" request.
- **The fan is zoomed in** (owner: "zoomed in a bit more, it's okay to have
  some bleed at the bottom"). The cards are about 30% larger, up to 330px on
  desktop and 56vw on phones. The stage height is unchanged, so the screens
  run off its bottom edge.
- **Background explains the companies** (owner: Appsindo "is basically a
  software house or an agency; also needs a brief summary about the
  companies"):
  - each timeline entry has one line on what the company is;
  - "Earlier work" opens with a sentence saying Appsindo is a software house
    and that the four projects are client work.
- **The case index heading is gone** (owner: "remove these"). "Selected work
  · four outcomes / Each opens its case study" is removed from the hi-fi, the
  site and the wireframe; the four cells stand alone.
- **The live scroll motion is back** (owner: "the parallax animation is gone
  when scrolling? check on the live site"). The hi-fi had re-implemented only
  part of the live `motion.js`. `liveMotion()` in the shell now ports the rest,
  per drawer once it has opened and settled (and once for the page outside
  the drawers):
  - the desktop parallax: `data-m="parallax"` moves from +24 to −24px with
    scroll, at 1024px and wider;
  - the cockpit close-up slabs drift from 5% to −5% inside their frames;
  - the entrances: `draw` (bars grow, lines draw), `reveal` and `stagger`;
  - the routing bar: scrubbed on desktop, played once on smaller screens.
  Measured: the parallax runs from +24 to −24px and the slab drift crosses 0
  mid-view, both still correct after other drawers above have opened.
- **Who each company is** (owner: "a brief description about the companies
  such as LinkAja, Komunal, Dash and Lumio"). The LinkAja, Komunal and
  Dash · Lumio heroes carry a quieter line under the description, after a
  short rule, saying what the company is. The Board subhead no longer
  repeats it: "I founded and ran a B2B product company for eight years, and
  have sat on its board since 2021." The wireframe shows the same lines.
- **Animation glitches fixed** (owner: "there are some animation glitches
  all over the site, check"). Found by a scripted read of the site at 1440px
  and 390px that records layout shifts, anything kept invisible on screen,
  and anything that fades after it was shown:
  - *The page jumped at load.* Fonts came from Google Fonts with
    `font-display: swap`. About 100ms in, Archivo replaced the fallback,
    the headline gained a line (+86px) and the index rewrapped. The fonts
    are now the live site's own files: inlined in the hi-fi, and in
    `assets/fonts/` on the site with the latin Archivo and Plex Mono
    preloaded.
  - *Too many fonts* (owner: "that's way too much fonts used"). The page
    uses only Archivo (one variable file) and IBM Plex Mono, latin and
    latin-ext subsets: 8 files, 227KB, of which only the 4 latin ones load.
    The live mock-ups' Plus Jakarta Sans, Manrope and Sora are set in
    Archivo, in CSS, inline styles and SVG `font-family` attributes alike.
    Georgia is kept in the Dash restaurant mock-up as the restaurant's own
    serif; it's a system font.
  - *Numbers counted while hidden.* Counts in drawers were measured at load,
    with the drawer shut, so they ran out of sight. They now count when
    their block rises in.
  - *A drawer stayed blank while it opened.* The blocks were hidden at once,
    but their rise-in only started after the 0.55s expansion. They now rise
    in as the drawer grows past them.
  - *Entrances played twice.* The stagger, `ba` and bar animations ran when
    a block rose in, then again when the drawer settled. Each effect now
    has one owner:
    - `entrances()` plays them once: with the block's rise-in in a drawer
      you open, and by scroll position on the page and in Background;
    - `liveMotion()` only builds the continuous effects.
  - *Parallax and slab drift snapped* when they were built. `follow()` now
    glides them to their scroll position over 0.6s.
  - *The opening flashed on phones.* The page paints before the
    end-of-page script runs, so the headline, intro and headshot showed,
    vanished and rose in. An inline script before the page adds
    `mk-pending`, which hides the pieces that rise in (the opening, the case
    headers, the index numbers) until GSAP holds them. A 3s timer releases
    them regardless, and reduced motion never hides them.
- **No key numbers for the cockpit** (owner: "we don't need this"). The
  Garmin concept has no outcomes to count, so its drawer goes straight from
  the screens, the question and the close-ups to "What I did".
- **Clients strip without its subline** (owner: "remove this"). "12 brands,
  from payments and e-commerce to retail and streaming" is gone from the
  hi-fi, the site and the wireframe; the strip has only its label.
- **Bug fixed on the way.** Removing the old flat close-up CSS left an
  unclosed `@media (max-width: 600px) {`, which pulled every rule after it
  into phone-only. It was caught before any publish or site build. All style
  blocks now balance.

## Lighthouse round (2026-10-12)

The owner ran PageSpeed Insights (mobile) on the live site. The same audit was
run locally on the same files, served gzipped like GitHub Pages:

| Mobile | Before | After |
|---|---|---|
| Performance | 62 | 96 |
| Accessibility | 96 | 100 |
| Best practices | 96 | 100 |
| SEO | 100 | 100 |
| FCP / LCP | 2.7s / 3.6s | 1.5s / 2.6s |
| Total blocking time | 830ms | 80ms |
| Speed index | 5.1s | 1.5s |
| Main-thread work | 8.8s | 1.8s |

What fixed it:

- **Shut drawers skip rendering.** Most of the page's 2,793 elements sit in
  closed drawers, yet they were styled and laid out, and ScrollTrigger
  re-measured them (one 763ms task). A drawer that has finished collapsing
  now gets `.mk-shut` (`content-visibility: hidden`). The class ships in the
  markup and comes off the moment the drawer opens. The no-JS rule overrides
  it, so every drawer still shows without JavaScript. The cockpit fan now
  centres itself on `mk-open`, since a shut drawer has no layout to measure.
- **The opening paints at once.** The opening paragraph is the largest
  element on first paint, and holding it back for a rise-in made LCP late.
  The opening no longer animates; the case headers still rise in.
- **No forced `ScrollTrigger.refresh()` at load.** New triggers measure
  themselves when they are created.
- **Contrast.** The meta line under an open toggle no longer dims to .45; it
  read 2.08:1 under the Background toggle.
- **Favicon.** `assets/favicon.svg` has three stacked slabs with the top one
  lime. It also ends the console 404 for `/favicon.ico`.
- **Lighter images.** PNGs (the client logos, a few screens) are re-encoded
  as WebP when that is smaller. The headshot ships at 208px (2x its 104px
  display): 6.9KB instead of 15.9KB.

Not fixable from the repo: GitHub Pages sets `Cache-Control: max-age=600` on
everything, so "use efficient cache lifetimes" stays flagged. File names are
content hashes, so a CDN with long caching could be put in front later.
Minifying `stack.js` would save about 4KB, not worth a build dependency.

## Impeccable audit and polish round (2026-10-27)

An audit of the built site with the Impeccable skill (15/20, no blockers), then a design critique (17/24) and a
polish pass. Tracker: https://claude.ai/artifact/9gDuAXrcAVR92KQuDSsSXu. Preview: Portfolio Hi-Fi v2,
https://claude.ai/artifact/4RueWNnvUFU4onFqKDnCUo. Shipped as PR #37.

**Audit fixes**

- **Stacks: blank until their turn is accepted.** A faint ghost of the finished slabs, and a soft lime glow under each
  stack, were tried and removed (owner: "the build should appear one step at a time, do not show the outlines of upcoming
  build; preserve the original animation sequence"). The build sequence, build-on-arrival and the one-at-a-time queue are
  exactly as before; a stack stays empty until its turn. With JavaScript off the empty canvases are hidden.
- **Footnote contrast** (the Komunal routing note, .45 to .6) and a 3px full-strength ring on the profile card. The card
  always had a ring, on its inner `.ee-in`; the first audit misread it.
- **Landmarks:** `header`, labelled primary nav, `main` around hero to contact, `footer`, a skip link, and real headings
  for "Let's talk" and the drawer titles (`role="heading"`).
- **Touch targets:** the small mono links get 44px hit areas through `::after`; the Close controls are 44px tall.
- **Escape** closes the case study the focus is in and hands focus back to its toggle.
- **Type in rem** for the shell CSS and the page's own inline text (`rem()` in `build_hifi.py`). Product mock-ups and the
  captured site CSS keep px, because they scale as drawings. About 327 px declarations remain.

**Polish**

- **Stacks** are larger (frame padding `[0.03, 0.05]`), bleed 40px toward the page edge, and use brighter secondary lines
  (`line2` #9d9a92) and heavier strokes (`W / 900`). No glow or stage behind them.
- **Toggle:** 15px label, and the meta line says what is inside (`TEASE` in `build_hifi.py`), in the body face.
- **Type:** `--fg-2` .78, `--fg-3` .64; small labels 12px; the drawer's "KEY NUMBERS / WHAT I DID" kickers are
  sentence-case headings (`HEADINGS`); the case header line is the lime number plus the cream name.
- **Drawers:** 64px between blocks. **Clients:** no tile fills, brighter marks, optical size per logo (`LOGO_SCALE`), and the
  logos cascade in once when the strip comes into view: the first row from the right, the second from the left, and so on
  (owner, from a comment on the artifact). Reduced motion and no JavaScript leave them in place.
- **A lead outcome numeral in each hero was tried and reverted** (owner: "put the metrics inside the case study, respect
  AUDIT.md"). Heroes stay clean: headline, one line, the stack. The numbers live in the drawer's Key numbers.

**Lab hero**

- A "Lab" band (`LAB_BAND`) introduces the two personal builds ahead of the e-ink case. Its line is new copy, approved by the owner:
  "Personal builds, made with Claude Code: real software on my own hardware, and a concept for an app I use every day."
- Each lab hero has a spec line (`SPEC`): hardware and design specs only, never outcomes, so the metrics stay inside.
- A faint workbench grid sits behind both lab cases (`.mk-lab`). Their canvases take `data-clear` and draw on a
  transparent ground so the grid shows through.

**Drawer stage (one shared panel)**

- The diagrams already shared one board (`design/sections/VIZ-STYLE.md`). The captured mock-ups and photos now sit on the
  same board, with the same head row (lime title, note on the right): `stage()` and `.mk-board` in `build_hifi.py` and
  the shell. Covered: Dash table app, captain app and back office, Lumio network and CMS, Chrona product, the two e-ink
  faces, the shoe tracker (flush) and the cockpit fan (flush, so it runs off the bottom edge) and close-ups.
- Nothing is boxed twice: the stage replaces the captured frames and captions, and product colours stay inside the screens.

**Background:** the toggle and its Close buttons are gone (owner: "remove this entirely, since it's just a small row").
Earlier work, capabilities and education are simply always open under the timeline; a drawer with no toggle still gets
its scroll motion (`hifi_shell.html`). The owner confirmed this is how they want it (they like it as is).

**LinkAja home screen (owner comments: "bring in the current LinkAja app screenshot, especially the home screen"; then
"this looks nothing like the screens in the routing in chat. the image is low res, recreate if necessary. match the phone
shells mockup").** A "Home screen · as it ships today" block sits after "What I did" in the LinkAja drawer. A cropped website render was too low-res and did not match the other phones, so the screen is recreated in HTML and CSS as `design/sections/linkaja-home.html`, in the same phone shell as the intent-routing chat and the shipped screens (375x812 canvas, scaled to fit). Owner direction on the next rounds: it should read as a showcase, but the first isometric version with rings, a red wash and glass plates was "too much", and showing two screens with the same contents was redundant. So the block is one phone shot as a true isometric close-up (CSS 3D with no perspective, `rotateX(54deg) rotateZ(-36deg)`, fourteen extrusion layers for the glass edge), bleeding off the bottom-right corner of a flush board with the caption on the left; no supergraphics or gradients, matching the Garmin cockpit glass. The "redrawn" remarks are dropped from the page. The screen's header carries a pale street-scene illustration (kiosk, elevated train, towers, a scooter), drawn as an inline SVG background after the one in the current app, and a headset agent icon, since the redesign introduced updated icons and illustrations. The board behind the phone carries a faint outline pattern of the redesign's icons and small illustrations (a kiosk, a scooter, sparkles), a few per cent white on the dark ground, tiled from an inline SVG (`_pattern()` in `build_hifi.py`) as a straight 4 x 3 lattice of upright motifs laid on the same isometric plane as the phone (`.mk-home-floor`, same `rotateX(54deg) rotateZ(-36deg)`), so its rows run at the phone's angle rather than scattered at random; the owner asked for this after the earlier supergraphics were judged too much, so keep it at this strength. The caption carries the background the owner gave (two short paragraphs, nothing invented): the revamp was to refresh the design and unify the visual style, introducing updated icons and illustrations for a better user experience; the work was driven by dashboards and research and improved information architecture, clarity and engagement (both from the site's own "What I did" copy); and it is still the design in the app today (owner: "the design is still using my revamped design"). The 70M+ figure is the Key numbers one. An earlier one-line version was cut to avoid describing the obvious; the owner then asked for more context.

**Infographic sizing (owner: "this section looks rather large for the information it holds ... let's see some design options").**
An options review ranked every drawer infographic by height against what it says; the owner took the recommendations.
The LinkAja OPEX chart is now a one-line strip (`linkaja-opex-chart.html`): the -80%, one lime line from month 1 (index 100)
to month 12 (about 20), both ends labelled, 109px for the board (the block was 342px); it still draws in once on view. Only the
known facts are drawn: the months between have no values. The Komunal tooling migration is a one-row band
(`komunal-tooling-migration.html`): the same two cards, marks and colours on one row, 93px for the board (175px before).
The rest of the review's trims were then done (block heights at 1440px, before to after): Sprint sync 800 to 589 (the opening
paragraph and the three result tiles are folded into the caption); One design system 642 to 523 (tighter cards, and the library
is one slim row under the three surfaces rather than beside them, because its connectors run up from its top edge to each
card); Placement routing 914 to 887 (the placement card is drawn once, above the two lanes, and the route check is wider with
one line per rail; it is still tall because that step carries the content, and the "what it moved" tiles repeat the funnel
below, which is the next cut if it should shrink further); Intent routing block unchanged in height (the phones set it) but
the ~72% / ~28% bar is gone, so the split is drawn once, in the support model. Content: the figures were checked and agree
(Key numbers, headline, chart and the support model say -80%, 70M+ and ~72%); an earlier note about -75% / 66M+ / ~68% came
from reading Key numbers while its count-up was still running, and was wrong.

**Lab accent (owner picked option A from the lab colour options).** The lab case studies (`lab`, `lab-ui`) use instrument cyan,
`oklch(0.84 0.12 215)` / `#5bdefb` (11.6:1 on the page ground), instead of lime: lime marks outcomes on the case studies and the
lab has none to report. It covers the "LAB" label and number, the stack canvases (via `data-accent` and the `palette` option that
`stack.js` already had, so the other stacks keep lime), the drawer titles, key numbers, connectors and status dots, and the Garmin
diagrams. Mechanics: `lab_accent()` in `build_hifi.py` swaps the lime literals in the lab cases' finished markup, and `.mk-lab`
in `hifi_shell.html` re-points `--lime`. Neutrals, amber for problems, nav and every other case are unchanged. Known trade-off:
the Garmin concept's own screens use a blue pointer; the frame cyan is lighter and greener, but they sit close in that drawer.
If the site accent changes in `theme.py`, the lab stays cyan on purpose.

**Still open:** the remaining px font sizes; two console warnings from GSAP ("target not found"); one 815KB image
(confirm it is lazy-loaded); no `robots.txt` or Person structured data.

## Stageshow demos in the site (2026-11-03)

Five product mock-ups are now looping React demos built with the [Stageshow](https://benji.org/stageshow) kit (MIT), in
`design/stageshow/`. They replace the sections they were rebuilt from.

| Demo (`design/stageshow/components/<id>`) | Where | Replaces |
|---|---|---|
| `linkaja-routing` | LinkAja drawer | `sections/linkaja-intent-routing.html` (two chat phones) |
| `linkaja-home` | LinkAja drawer | `sections/linkaja-home.html` (the isometric phone) |
| `komunal-shipped-flow` | Komunal drawer | `sections/komunal-shipped-flow.html` (four screens side by side) |
| `ai-decision-desk` | Independent drawer | `sections/ai-decision-desk.html` |
| `ai-chrona` | Independent drawer | the Chrona screenshot with its animated overlay (the write-up beside it stays) |

The replaced `sections/` files stay in the repo for reference; `build_hifi.py` no longer reads them.

**Owner decisions from review**
- Kept these five; the Dash, Lumio and Lab rebuilds were dropped (those keep their current mock-ups), and the infographics
  (wave 2: OPEX chart, funnel, support model, tooling migration, the Garmin pipeline and so on) are on hold.
- Komunal: the added BPR Artha Sejahtera card and the plain building glyph in place of the bank marks are fine.
- Chrona: the drafted message and the free window are fine. The **aura glow** is kept (the old animated overlay, a coral light
  travelling round the AI card's edge, rebuilt in CSS as a ring over a halo). After the invite is sent the ring stays dim, so the
  card still reads as the AI's. The bold coral line along the top of the card is gone.
- LinkAja home: superseded by the real-screenshot version below (2026-11-14). The
  Bayar button carries the QRIS logo (Wikimedia Commons "QRIS logo.svg", cropped to the mark, white); swap in the official asset.
- LinkAja routing: superseded by the inline-card version below. The agent queue card is in English (an agent-side surface); the phone stays in Indonesian.

**How they are built into the page**
- `design/stageshow/vite.site.config.ts` bundles the five into one ES module plus one stylesheet (about 123KB and 22KB gzipped;
  the kit's brand-mark registry is stubbed out). `build_site.py` runs it, applies `theme.py` to the output, names the files by
  content hash and copies them to `assets/stageshow/`.
- `build_hifi.py` puts a placeholder (`ss_mount()`) where each demo goes: a box with the demo's aspect ratio for both its designs,
  holding the finished frame as a poster (`design/stageshow/build_posters.py`, WebP files in `site/posters/`). Copy, heads and
  sizes are read from each component's `meta`.
- The page's script loads the bundle the first time a case study that holds a demo opens (also on a deep link), then mounts each
  placeholder in it. Nothing loads before that, so the first load did not get heavier; without JavaScript the posters stand in
  and the page still reads in full.
- Measured on the built page, mobile profile at 4x CPU slowdown, median of three, before and after: FCP 344 and 324ms, LCP 372
  and 328ms, total blocking time 1100 and 510ms, layout shift 0 and 0, `index.html` 587KB and 476KB (the old Chrona screenshot
  and the isometric home block are gone). Opening a case study adds one stylesheet and one module request.
- Phones get the 358px column the compact designs were drawn for: the board's side padding moves onto the text
  (`.mk-board:has(> .ss-box)` in `hifi_shell.html`).

**Quirk to know about.** `kit/stage.tsx` picks the layout from the width of its fit box, which is capped at the wide design's
width. `linkaja-home` has a 400px wide design under a 560px threshold, so it always draws its compact (358px) design; its
`meta.sizes` say so and it ships one poster. (`komunal-shipped-flow` now has a real wide design, 820px with the step rail beside the
phone, and ships two posters.) The review lines in a REHEARSAL.md were taken in that state.

**Changing a demo.** Edit it in `design/stageshow/components/<id>/`, run `python3 design/stageshow/build_posters.py` if its
finished frame changed, then rebuild (below). The review page `design/mockups/stageshow-components.html`
(`python3 design/stageshow/build_review.py`) shows the same components outside the site.

## LinkAja home and chat from the live app (2026-11-14)

The owner supplied four screenshots of the live Android app (home, Pusat Bantuan with its tour, the help centre, the LinkAja Support chat) and
approved showing the real name; the balance was then changed from Rp9.701 to Rp2.150.000 at the owner's request (comment on the hi-fi artifact).

- **`linkaja-home`** is redrawn from the home screenshot: "Hai, DENNY RYANTO", Saldo Kamu Rp9.701, Saldo Bonus 0, Easycash "Cek di Sini", the
  wallet actions (Isi, Kirim, Tarik Saldo, Semua), the eight real services, the real "Berbagi di setiap transaksi" banner, the first
  "Spesial Hanya Untukmu!" promo card under the tab bar, the five real tabs. An Android frame, Mulish (the app's face, already shipped for
  Komunal). Positions are in screenshot px scaled by `--k` (412 pt / 900 px), so they can be re-read off the screenshot. The service and wallet
  icons, logo, header buttons, banner and promo strip are **cropped from the screenshot** (`components/linkaja-home/img/`, 112KB, inlined
  into the bundle); status bar, balance card, labels and tab bar are drawn. The invented banners 2 and 3, `art.ts` and the carousel are gone.
  **It is a still** (no script): there is one screenshot, so nothing real to advance to. Open: a real second and third promo card would
  allow the carousel back.
- **`linkaja-routing`** now follows the real support chat: the greeting by name, then the four options as one **inline interactive card**
  (icons cropped from the screenshot), the composer locked ("Silakan klik menu yang tersedia"). A cursor taps "Keluhan mengenai transaksi";
  that is the user's message, it is classified, and the case lands in the agent queue with its attachments as before. **Dropped:** the earlier
  limit question resolved without an agent and the typed fraud report (menu picks have no free text to classify). Illustrative: the intent
  label, the reply, the agent line and the queue. Stage is now 598x470 (wide) and 358x450 (compact). The page's lead line and alt texts changed.
- Rebuild: `python3 design/stageshow/build_posters.py`, then `build_hifi.py` and `build_site.py` as in the technical notes. The page
  captures come from `grab-sections.js` and `grab-clients-cockpit.js` writing into `<workdir>/hifi/` (not the workdir root).

## LinkAja home: before/after tried and dropped; the icon set stays (2026-11-15)

A before/after for the home screen was built and reviewed on the hi-fi artifact, then removed at the owner's request ("remove the before and
after narrative"). Tried, in order: a left-to-right wipe over the two screens with five reasons (the wipe had nothing to do with the active reason
and lagged); a vertical reveal walking down the screen; two phones side by side with stepped highlights, then with a magnifying lens and one-line
reasons. The code is in the git history (PR #48's earlier commits) if it comes back; the redrawn pre-revamp screen (`linkaja-home-before`) was deleted with it.

What stays, after the live home screen demo:
- **The icon set**: the app's 53 service icons in its seven groups, cut from a screenshot of the app's Product LinkAja list into one 8-column sprite
  (`design/images/linkaja-icons.webp`, 51KB, 96px tiles, in list order; the sprite rule is added in `build_hifi.py`, `ba_wall`). Family names only,
  no counts or captions (owner: "too detailed"). Some tiles carry third-party marks (Telkomsel, My Pertamina, BAZNAS) because the app's list does.
- **Colour by family, against the old glyphs** (owner: "emphasize color coded icons in comparison to the old ones"): a "Before" row of the
  pre-revamp home screen's eight bare glyphs (redrawn Lucide glyphs in mixed weights and colours, on the app's light ground; SVG kept in
  `design/images/linkaja-old-icons.json`), then "After: colour by family", each family with a swatch and a left rule in its colour (sampled from its tiles, `BA_COLOURS`).
- **The old screen as a shadow** (owner): the redrawn pre-revamp screen (`stageshow/components/linkaja-home-before`, restored, poster only, its service icons
  now filled in the one red-to-blue gradient) sits tilted behind the live phone, dimmed and clipped to the phone, with a "Before" chip (`la_home`, `.la-ghost`).
  The live demo's stage ground is transparent inside `.la-home` so the shadow shows beside it. Hidden where the board is narrower than 620px.
- **Five short points under the home demo** (`LA_POINTS`, `la_home` in `build_hifi.py`; owner: "bring back the short points", then "narrate them as what changed"):
  under a "What changed" heading, each told as the change it made in one short sentence.
- The old glyphs are **filled**, all in **one red-to-blue gradient** with white details (owner: the old home screen icons had only that one gradient, so they could not be told apart by colour).
- **Its reveal** (`iconWall` in `hifi_shell.html`), like the app: when the wall comes into view (IntersectionObserver, since it sits in a drawer),
  the families appear one after another and their tiles pop in (`back.out`). Without JS or with reduced motion everything is simply shown.

## Komunal in the live app's type and colours (2026-11-06)

The Komunal design system board and the shipped-flow demo were redrawn from four screenshots of the live DepositoBPR app (Beranda,
BPR list, Detail BPR). Read from them:

- **Two typefaces, not one.** Poppins (500/600/700) for headings, amounts, buttons and bank names; Mulish (400-800) for body text,
  labels and tags. Sizes were calibrated by measuring the same strings in both (a heading is about 1.3x the body).
- **Palette** (sampled): primary `#255ADC`, the sky gradient `#359DFF > #2C7CEF > #275EDF` (home card, headers, main button),
  ink `#0E1D30`, grey `#656A72`, ground `#E9EFFD`, product band `#F7FAFF`, line `#E4E7EE`, interest rate / success `#3FC89A`,
  "Buka" `#3AC149`. `#158A66` is the same green darkened for small text on white (the app's green is about 2:1 there).
- **Shapes:** cards 20, buttons and inputs 16, icon tiles 12, tags and chips fully round; white cards with a 1.5px line on the pale
  blue ground; the floating tab bar and the gradient header with a white sheet over it.

Where it lives:

| What | Where |
|---|---|
| The font files (latin subsets of Poppins 500/600/700 and Mulish variable) | `design/fonts/` |
| Registered on the page | `build_hifi.py` (`APP_FONTS`); `build_site.py` moves them to `assets/fonts/` with the other faces. Not preloaded: they load when the Komunal drawer first shows them. |
| Registered for the demo harness (posters, filming) | `design/stageshow/harness/fonts.css` |
| Design system board | `sections/komunal-design-system.html`: tokens on `.kds-wrap`, offer card drawn as the app draws a product, before = each team's own typeface, blue, radius; after = the app's tokens |
| Shipped-flow demo | `stageshow/components/komunal-shipped-flow/` (`flow.css` carries the same tokens as `--kd-*`) |

Changes to the demo: an **Android** frame (the app is one; the kit's `android` frame, own status bar drawn in each screen), screens laid
out at 412 wide; the first screen is the live **Detail BPR** page with its product cards in place of the old product list; the
success screen has the app's gradient header with the sheet over it; amount, rails and instructions keep their logic and strings.
The Mulish italic ("minimum penempatan" is italic in the app) is not shipped, to save 32KB; it is set upright.

Placeholders to replace with real values: BPR Artha Sejahtera's city (Semarang) and its product cards other than the 12-month, 6,75%
one (minimums Rp5, 10, 25 and 50 jt; 3, 24 and 36 months; 6,25%, 7,00% and 7,25%). The 12-month card's minimum (Rp10 jt) is a placeholder too.
The board's type specimens are labelled "heading" and "body": typefaces are still never named in visible text (VIZ-STYLE.md).

## Board side-padding audit (2026-11-06)

Every `.mk-board` in the built page was screenshotted at 1440, 1024 and 390 and the first and last columns that differ from the
board ground were measured (the DOM boxes are not a good proxy: stage backgrounds and rounded corners count as content). Found and fixed:

| Board | Before (left / right) | Cause | Fix |
|---|---|---|---|
| Chrona | 40 / 28 | `.cr-phone { left: 12px }` in the stage | `left: 0`, the outcome card moved 12px with it (`chrona.css`); poster regenerated |
| Dash tablet and laptop | 28 / 17 | the laptop's hinge lip is `width: 104%; margin-left: -2%`, so it overhung its column | `div:has(> [style*="width: 104%"]) { padding-inline: 2% }` in `hifi_shell.html` |
| LinkAja home | 178 / 215 | the column was the 400px stage width, the phone is 358 with a 16px inset in it | `SS_INSET` in `build_hifi.py`: column the width of the drawing, frame bleeds out by the inset |
| LinkAja chat | 79 / 122 | the agent card stops 43px short of its frame | same, 43px on the right, in % so it scales |
| Decision desk | 76 / 99 | the lead lined up with the stage edge, the panel is 24px inside it | `SS_LEAD_INSET` |

Left alone: the lab's e-ink photo and the lab cockpit (full-bleed images by design); the phone-width Chrona and Komunal (the stage runs
edge to edge on purpose). Residual: LinkAja chat between about 900 and 1100px wide, where the demo is on its compact design and the
frame does not fill its column (35px, was 51).

## Copy trim and Swiss type/grid options (2026-11-11)

Owner: "too much copy, too many remarks after a diagram or a project showcase"; wants options for typography and layout,
"aiming for a minimalistic clean swiss grid layout".

**Copy trim (built into the site).** Rule: a diagram has its title; a remark under it stays only if it says something the
drawing cannot (a disclaimer, a fact), in one or two short sentences.

| Where | Before | Now |
|---|---|---|
| LinkAja problem / fix | two paragraphs beside the board (they repeated the hero line) | gone; the board has a head row and sets before and after side by side |
| LinkAja support model | closing caption | gone (the diagram already says "not a blanket bot") |
| LinkAja shipped screens | "As shipped: ..." caption | gone |
| LinkAja home, routing (demo leads) | 4 sentences; 2 long ones | 2 short sentences each |
| Komunal transformation map, tooling migration | closing captions | gone (both repeated "What I did") |
| Komunal design system, sprint sync, placement routing | 3 to 4 sentence captions | 2 short sentences |
| Komunal routing note, funnel caption | long notes | the NDA / "lift is actual" disclaimers only |
| Komunal shipped flow, decision desk, Chrona (demo leads) | 1 to 2 long sentences | 1 short sentence |
| Chrona engine | caption | gone; the habit loop keeps "North Star: the share of invites sent through Chrona." |
| E-ink lab | intro paragraph above the faces (repeated the hero line) | gone |

Left alone: Key numbers context lines, "What I did", the company lines, the cockpit's "The question" write-up, the
shoe tracker text, every "ILLUSTRATIVE" tag and the "not affiliated with Garmin" line. These are the next candidates if it
should go further.

**Type and grid options (the owner picked C × 1; built, see the next section).** `design/mockups/type-grid-options.html`
(https://claude.ai/artifact/HHQayFJuMsUMDfZpdapivi; refresh its stack copy with `inline_stack.py`). One live preview of the
opening, the case index and the LinkAja case, redrawn by any pair, with a 12-column overlay.

- Type: **A** Archivo at normal width (no new files, mono caps kept); **B** Geist + Geist Mono; **C** Inter Tight only,
  labels in sentence case, no mono (recommended).
- Grid: **1** Hanging index, a label column of three with content hanging from column 4 (recommended); **2** Poster, very
  large flush-left headlines; **3** Register, the work as a table whose rows open, which drops the separate outcome band.

## Swiss build: type C on grid 1 (2026-11-11)

The owner picked **C × 1** from the options page and asked to fold in the cheap fixes from a Hallmark audit
(`Nutlope/hallmark` v2.0.0, `audit` verb, run on the built page). The audit's main finding was typographic: tracked
mono capitals on nearly every label (its gates 67 and 64), kickers above headings (54) and middle-dot strings (63).

**Type.** One family outside the drawings: Inter Tight at first (replaced by Switzer and Clash Grotesk the same day, see
"Type pair" below), a variable file for 400 to 600 in `design/fonts/`, the only font preloaded. Two weights (400 text, 500 heads and names). Labels are sentence case, 13px, untracked; no mono on the site
itself. `SAY` in `build_hifi.py` lists every label the captures and section files spell in capitals with what it says
now; the build stops if one is missing. Scale: 13 label, 14 to 18 text, 15 label titles, heads `clamp(30px, 3.4vw, 46px)`,
the headline `clamp(40px, 6.2vw, 84px)`, key numbers `clamp(40px, 5vw, 64px)`.

**The drawings are restyled too** (owner: "let's restyle the drawings"). Archivo is gone from the page.
- Diagrams (`design/sections/`, all but the terminal easter egg): Switzer (first Inter Tight), labels in sentence case, no tracking, no
  dot-joined strings. Mono stays only where it is the material: the design-system board's token names, the terminal,
  and type inside product screens.
- Captions on the boards that came from the captures (Dash, Lumio, the e-ink faces, the shoe tracker, the Chrona
  write-up) go through `swiss_inline(..., strict=True)` and `SAY`.
- Product screens (drawn at full size and scaled, or image-role drawings) keep their own design; only their stand-in
  family changed from Archivo to the site's text face. Their capitals are the product's, not the site's.
- The five demos set their page-face text in the site's text face (`--ss-font`); the harness loads it and the posters were
  regenerated.
- (Superseded by the type pair below: the file was our own subset of the variable Inter Tight, latin plus the arrows,
  declared for 400 to 800.) Page fonts: 12 files, 250KB, one preloaded
  (was 14 files, 411KB).
- The link-preview image (`og_image.js`) uses the same type and was re-rendered.

**Grid.** Twelve columns in the 1216px column, 24px gutters (`.mk-hang` in `hifi_shell.html`). The label column is
columns 1 to 3 (`.mk-hl`); everything else hangs from column 4 (`.mk-hb`). Below 900px it is one column, label first.

| Piece | Label column | From column 4 |
|---|---|---|
| Opening | Portfolio 2026, the role | headline (4 to 12), then the text (4 to 8) beside the profile card (9 to 12) |
| Case index | none: four cells of three columns, no icons, no vertical rules | |
| Clients | "Clients and brands" | the logos |
| Case hero | number (lime), name, role, dates, one a line | title and description (4 to 8), the stack (9 to 12); toggle under them |
| Case study units | the title, quiet note lines, and the remark that used to sit under the drawing | the numbers, the list, or the board |
| Background | "Background", the years | headline, the timeline three columns a company |
| Contact | "What I'm looking for" | "Let's talk", the text, the buttons, the footer line |

Units are built by `unit()`, `stage()` and `figure_unit()` in `build_hifi.py`; `figure_unit()` lifts a section file's
`-head` row and top-level `-cap` / `-note` paragraphs into the label column, so the section files are unchanged in shape.

**Earlier decisions this replaces** (they followed from the pick, flag any to restore):
- The toggle is left-aligned at column 4 with the chevron before the label, no longer centred caps. The bob, the flip and
  the label crossfade are kept. Its line reads "3 min read. Home screen today, …".
- Key numbers are left-aligned on the grid, no centred band or vertical rules.
- Heroes no longer alternate sides: the text is always at column 4 and the stack at column 9.
- "What I did" is one column at a reading measure, without dash markers.
- The case index has no icons; the capabilities are one a line instead of dot-joined.
- The "Lab" band title is at head size, not 84px.
Kept as they were: the profile card with its spinning seals and its easter egg, the stacks and their build, the drawers'
behaviour, deep links, the lab's cyan accent, every drawing.

**Cheap fixes folded in.**
- Decorative SVGs get `aria-hidden` unless they carry a name (`fixes()` in `build_hifi.py`; 51 on the old page).
- `overflow-x: clip` on `html` and `body`.
- The travelling dots in the problem/fix board and placement routing move by `transform` (a track the size of the
  connector carries the dot). (The funnel bars now do too, see the 2026-11-11 phone note below.)
- The scissors character in the sprint diagram is an SVG; the governance block's `h4`s are `h3`s; the design-system
  swatches wrap three a row so their names fit; a straight apostrophe is curled.
- The focus ring sits on the profile card itself, not its inner face.
- `:active` states on the links and the toggle; tabular figures on the numbers.

Not changed, with reasons: the Hallmark findings inside product screens (pure white, the Komunal "before" gradient, low
contrast in mock UI), the "hidden at rest" classes (all script-scoped: `kop-pre`, `idle`), the 883 colour literals (how
the page is assembled), the word budget (a portfolio, not a landing page). 

Checked on the built page: no console errors or failed requests; no horizontal overflow at 1440 or 390; the opening fits
1280 × 800; deep link, index link, toggle, Escape and focus return work; a stack builds on arrival; the LinkAja demos mount.
Static linter counts, before to after: unlabelled SVGs 51 to 0, tracked-caps labels 106 to about 83 and mono labels 30 to 27
(what is left is inside the drawings and in unused captured CSS), dot strings 19 to 7.

**The hi-fi artifact is one page, updated in place** (owner: "so we don't have to keep adding new artifacts"). It is
"Portfolio Hi-Fi", https://claude.ai/artifact/4RueWNnvUFU4onFqKDnCUo (it was "Portfolio Hi-Fi v2"; the title no longer
carries a version). To publish an iteration: build, copy `<workdir>/portfolio-hifi.html` and the two files in
`assets/stageshow/` into one folder, replace `%%SS_JS%%` and `%%SS_CSS%%` in the page with `stageshow/<file>`, and
publish to that URL with the two bundle files as supporting files, so the demos run in the artifact too.

### Type pair: Clash Grotesk and Switzer (2026-11-11)

The site's family is now a pair instead of Inter Tight: **Clash Grotesk** for headings, big numbers and the wordmark
(`--head` in `hifi_shell.html`: `.mk-h1`, `.mk-h2`, `.mk-lab-t`, `.mk-key-n`, `.mk-idx-n`, `.mk-brand`, `.mk-fan-cap strong`,
the profile card's name and the "Let's talk." heading, plus the name, headline and numbers in `og_image.js`), and
**Switzer** for everything else, diagrams and demos included (`--display`, `--ss-font`).

- Why: the owner wanted more character, and Hallmark's font guidance lists Inter-family faces as the unchosen default.
- Source: both are Fontshare variable fonts (Clash Grotesk wght 200 to 700, Switzer wght 100 to 900), ITF Free Font
  License, self-hosted as `design/fonts/clash-grotesk-var.woff2` and `switzer-var.woff2`. Latin only, so the latin-ext file
  is gone. Both faces are preloaded; the case studies' own faces still load on demand.
- Arrows: neither face has U+2190-2193 (the site uses them in the 0 to 1 mark, W to D and "Fund to Complete"). `design/fonts/arrows.woff2`
  (about 1 KB, `pyftsubset` of the old Inter Tight file, unicodes U+2190-2193) is registered as `Mk Arrows` with that
  `unicode-range` and follows the family in every font stack, so arrows draw in a matching face, not a system fallback.
  It is not preloaded. The Inter Tight files were deleted.
- The two Fontshare faces are registered without a `unicode-range` because they do not cover every codepoint the old range
  named (no U+2191 and U+2193, no general-punctuation spaces).
- Neither face has tabular figures; `font-variant-numeric: tabular-nums` stays in the CSS but does nothing for them.
- Heading metrics: weight 500, letter-spacing -.02em; the headline sets on exactly two lines at 1280 and 1440px.

### Heading face: Archivo expanded replaces Clash Grotesk (2026-11-12)

The owner compared nine heading faces on `design/mockups/display-type-options.html` (each set at the same sizes as the site, with a
side-by-side of the headline) and picked **option F, Archivo expanded**. Clash Grotesk is gone from the build.

- Face: Archivo, one variable file (`design/fonts/archivo-var.woff2`, Google Fonts latin, SIL Open Font License 1.1) cut with fonttools
  to wght 500 to 900 and wdth 100 to 125, 59 KB (the full file is 90 KB). Registered in `SITE_FONTS` with `font-weight: 500 900` and
  `font-stretch: 100% 125%`; it is the preloaded heading face. `--head` is `'Archivo', 'Mk Arrows', system-ui, sans-serif`.
- A font-family token cannot carry the width, so every rule that reads `--head` sets `font-stretch: 125%` after its `font` shorthand
  (the shorthand resets it), and the two captured headings kept as inline styles (the card's name, "Let's talk.") get the same
  declaration from `in_head()` in `build_hifi.py`. Weight 800 for the headline, h2s, key numbers, index numbers and lab title; 700 for the
  wordmark and the fan caption.
- `DROP_FAMILIES` still strips Archivo from the captures and mock-ups (they become Switzer, as before), but its Archivo branch skips the
  heading stack (Archivo followed by Mk Arrows), so the new rules and inline styles survive `one_type()`. Checked on the built page:
  every element whose computed family starts with Archivo is a heading element (brand, h1 and its `.ol` letters, h2s, key and index
  numbers, lab title, card name, "Let's talk.", fan caption).
- Sizes, before to after (about 70% of Clash for the headline, about 80% for the rest, as on the options page; Archivo expanded 800
  is much wider): headline `clamp(40px, 6.2vw, 84px)` to `clamp(28px, 4.3vw, 59px)` (27 to 40px from 7.7vw under 600px), line height
  .98; h2 `clamp(30px, 3.4vw, 46px)`/1.04 to `clamp(23px, 2.5vw, 34px)`/1.08; key numbers and lab title `clamp(40px, 5vw, 64px)` to
  `clamp(32px, 4vw, 51px)`; index numbers `clamp(30px, 3.2vw, 40px)` to `clamp(24px, 2.6vw, 32px)` (phone 26 to 30 becomes 22 to 26);
  wordmark 15px/500 to 14px/700; fan caption 22px/500 to 18px/700 (19 to 16 on phones). Letter spacing stays -.02em (-.01em on the
  wordmark). The opening still fits 1280 x 800 (headline bottom 264 to 215, card bottom 792 to 743).
- The link-preview card (`og_image.js`, both variants) uses the same face; the video variant's name, headline and numbers moved to
  Archivo 800 at 17, 72 and 32px. `assets/og-image.png` was re-rendered. The Clash line in `design/stageshow/harness/fonts.css` was
  removed (nothing in the demos used it).
- Matrix easter egg (`design/sections/egg-matrix.html`): its canvas headline is set in `800 40px Archivo`, which used to fall back to
  Arial Black and now draws in real Archivo at normal width. Checked at 1440 and 390 against the old fallback: still legible, centred and
  inside the canvas (the font size is fitted to the grid width), only a little narrower and lighter, so nothing was changed. The terminal and
  profile-card eggs open, close and flip as before, and none of them names Clash.
- Rolling "outcomes": the roll's clip window was cut `.07em` below the top of each letter slot, tuned for Clash, and the rolling digits
  (Archivo expanded 800, 41 to 47px at 1440) were wider than most slots and overlapped their neighbours. The window is now exactly the
  slot (`clip-path: inset(0 -.2em)`, was `inset(.07em -40% -.12em -40%)`), so no glyph inside its slot is cut and no neighbouring digit
  peeks in, and the rolling digits use `font-stretch: 100%` (the settled letters stay expanded). Layout is unchanged: the h1 and every slot
  sit where they do with the roll disabled.
- Two follow-ups. The profile card's row labels (Experience, Now, Board, Certified) were 50% cream inline in the capture, which the
  Impeccable detector measured at 4.4 to 4.49:1 on the card's gradient; `build_hifi.py` now rewrites them to 58% (about 5.7:1 sampled
  on the lightest point behind the labels at 1440 and 390; the values beside them stay at 88%). The h2 max went from 34px to 32px
  (`clamp(23px, 2.5vw, 32px)`), which brings the Komunal h2 from 4 lines to 3 at 1440 (the hero text column is 493px there and the h2
  has no narrower max-width; it already had `text-wrap: balance`); LinkAja was already 2 lines at 1440, and nothing at 1280, 1024
  or 390 changed.

### Phone check of the drawings, funnel bars, read times (2026-11-11)

**Phone check.** All six case studies opened one at a time at 390 x 844 (spot-check 360), reduced motion, demos `ss-ready`;
every `.mk-block` screenshotted at 2x and looked at, plus a script for right-edge overflow, text under 11px outside product
screens, clipped text, overlapping text boxes and board side padding. Result: the diagrams hold up. No horizontal overflow, no
text under 11px outside product screens, no board with uneven side padding, no connector pointing at nothing. Fixed one thing:
in the sprint sync, the 12px request dots (plus halo) on a ~170px track merged into blobs at 360 and 390, so a request
disappeared; `@container (max-width: 420px)` in `komunal-sprint-sync.html` makes them 9px. Desktop is pixel-identical.
Left for a decision (not changed): Chrona's compact stage crops the top of the phone by design (`top: -90px` in `chrona.css`);
two Product dots in the sprint sync still touch (their data positions are 10px apart on the track); in the Dash back office
and Lumio CMS mock-ups the main pane above the content is blank, at every width (product screens); the checker's remaining
"overlap" hits are line boxes of wrapped text and clipped parts of the demos, not visible collisions.

**Funnel bars.** `komunal-funnel.html` no longer animates `height`. Each bar keeps its full height and scales from its
foot (`transform: scaleY(0)` in the idle state); the value label is now a sibling of the bar, not inside it, and travels the
same distance with the same curve, duration and stagger (`translate(-50%, calc(var(--p) * 1.5px))` in the idle state), so it rides
the bar top without being scaled. Same timing, finished state and reduced-motion behaviour; the markup is still the final state,
so the page is complete without script. One visible difference: the 4px top corners are scaled with the bar while it grows.

**Read times** (`READ` in `build_hifi.py`), re-measured on the built page with the case study open. Words in the reading copy and
diagram labels at 230 a minute, leaving out text inside the animated demos (`[data-ss]` holds every frame of the loop) and inside
scaled product screens; 8s per image up to 8, each scaled product screen counting as one image; 30s per demo; 30s for the case
studies with drawings from `design/sections/` (linkaja, komunal, ai, lab; not board or lab-ui). Words / images / demos, unrounded
minutes, old to new: Linkaja 308 / 4 / 2, 3.37 min, 3 to 3; Komunal 810 / 0 / 1, 4.52, 7 to 5; Board 244 / 8 (18 counted, capped) / 0,
2.13, 4 to 2; AI 342 / 0 / 2, 2.99, 3 to 3; Lab 347 / 3 / 0, 2.41, 3 to 2; Lab UI 197 / 7 / 0, 1.79, 2 to 2. Note: the built page has
no element carrying `data-fit` (the build's regex and the page script's `[data-fit]` find nothing in the output), so the scaled
screens were identified by their computed `scale()` transform.

## Impeccable polish pass (2026-11-11)

A final quality pass with Impeccable (`pbakaus/impeccable` 4.8.2, its `polish` command), on the built page at 1440, 1024,
768 and 390. Polish preserves the look and fixes what is unfinished; it is not a redesign. The detector ran once, at the end.

**Fixed**
- **One page gutter.** Between 601 and 820px the case index, the clients strip and the top bar kept a 40px gutter while the
  sections had already dropped to 24px, so their left edges disagreed. Every wrap now reads one token, `--pad`
  (40px, 24px from 820, 16px from 480), in step with the captured `[data-r~="wrap"]` rule.
- **Profile card on small laptops.** From 901 to 1180px four columns were too narrow for the card (every row wrapped and
  the card ran far below the text). It now sits under the text, both from column 4.
- **Skip link hover.** The captured stylesheet turns every hovered link lime, which is the skip link's own ground: lime
  on lime. It keeps its ink on hover.
- **Diagram text contrast.** The diagrams' quietest ink (`#8b8d98`) read 4.2:1 on their tile ground; it is `#9d9fab` now
  (about 5.3:1), in all 16 section files.
- **Heading levels.** The label column's titles are real `h3`s instead of `div`s with a heading role, so no level is
  skipped anywhere (61 headings, checked with every case study open).
- **Browser surfaces.** The scrollbar, form accents and the tap flash take the page's colours (`scrollbar-color`,
  `accent-color`, `-webkit-tap-highlight-color`); text selection was already themed.
- **Clean-up.** The unused rules of the old scroll-pinned cockpit are dropped from the captured stylesheet (they left a
  second sticky element in it), `blocks()` is removed from `build_hifi.py`, and the `tabular-nums` declarations are gone
  because neither face has tabular figures.

**Detector findings left alone, with reasons**
(The glow, nested-card, cramped-padding and grid items below were later adjusted at the owner's request; see "Glow, nested cards, lab grid and style attributes".)
- *Low contrast, tiny text, wide tracking, flat hierarchy:* all the remaining ones are inside product screens (LinkAja,
  Dash, Lumio, the Komunal app), which are shown as designed.
- *Nested cards and cramped padding:* the diagrams' node cards on their board, and screens set flush in device frames.
  That is the drawings' established language (`design/sections/VIZ-STYLE.md`), not page structure.
- *Coloured glow:* the lit connectors and travelling dots in the diagrams, and the terminal easter egg's green. Impeccable
  counts a zero-offset coloured halo as decoration; here it marks the "lit" path. Left for the owner to decide.
- *Grid background:* the lab's faint workbench grid, an earlier owner decision.
- *Images at opacity 0:* the demo posters and crossfades, which are meant to be hidden until used.
- *Case numbers 01 to 04:* Impeccable discourages section numbers unless the sequence carries information. Here they tie
  each case to its cell in the index, so they stay.

## Safari safeguard for scaled screens, made to take effect (2026-11-11)

**What was wrong.** The product screens (four LinkAja phones at 375px, the Dash tablets at 1024px, the Dash and Lumio
laptops at 1440px) are drawn at full size and scaled into their frames with an inline
`transform: scale(calc(100cqw / 375px))`. `portable()` in `build_hifi.py` was meant to rewrite that to
`tan(atan2(100cqw, 375px))` (typed length / length arithmetic is not supported by older Safari) and mark each screen
`data-fit="<width>"` so the page script sets an exact scale. Its regex only knew `calc(100cqw * (1 / 375px))`, a spelling
the markup does not use, so the built page had no `data-fit` and no `tan(atan2(`, the script found nothing, and
`floor_type()`'s `data-fit` test never matched either.

**What changed.**
- `portable()` also rewrites `calc(100cqw / Npx)` (whitespace-tolerant) and marks every inline scale `data-fit`. All eight
  screens in the page now carry it. No stylesheet scales by `cqw` (the one other `cqw` rule is the background video's cover
  sizing, which is not a scale), and the stageshow sources have none, so nothing else needed the marker.
- `floor_type()` now runs on markup that has been through `portable()`, so its `data-fit` test works: product screens keep
  their px sizes instead of being converted to rem. At the default 16px root the pixels are the same (checked: the built
  page differs only by rem-to-px inside screens, and no font size inside a screen is under the 11px floor); with a larger
  browser font size the screens no longer re-flow inside their fixed-size drawing.
- The page script (`hifi_shell.html`) measures the frame's fractional content width (not the rounded `clientWidth`),
  sets `scale(w / fit)` on load, on `ResizeObserver` and window `resize`, and refits a case study's screens when it opens
  (`mk-open`; a shut drawer is `content-visibility: hidden` and measures 0 until it opens). It also works without
  `ResizeObserver`. The screen's parent is the frame that has `container-type: size`, with no padding or border, and the
  transform origin is left top.

**Tested (Chromium only).** Screen widths at 1440 and 390 with the case studies open, before and after: identical
(within 0.01px), and the element screenshots are pixel-identical apart from animated content. A browser that ignores the CSS
scale was simulated by stripping every `cqw` transform before the page script runs (Playwright `addInitScript` plus a
`MutationObserver`): on the new build all 8 screens land within 1px of their frame at 1440 and 390, after resizing
(1024, 700, 390, 1440) and for case studies that were closed at load; on the previous build the same test fails for all of
them (screens stay at full size). Playwright WebKit is not installed here, so **this has not been verified in real Safari**.
Found here and fixed in the next section: in the built markup the font-family rewrite leaves unescaped single quotes inside some single-quoted
`style` attributes on the screens' wrappers, which cuts those attributes short (the font stack and whatever follows it, such as
`display: flex`, on all eight); it predated this change.

## Glow, nested cards, lab grid and style attributes (2026-11-11)

The advisor settled the findings the polish pass left open. All changes are in the sources; `index.html` and `assets/` were rebuilt.

**Lime glows removed from the diagrams.** Kept: solid lime fills, strokes and dots, the 1px and 1.5px lime outlines, the terminal
easter egg and the profile-card spark, everything inside product screens and demos, focus rings, the generative stack.
Removed: the 5px translucent outer ring and the long blurred drop under lit nodes (`.ce-ai`, `.ce-out`, the `s2`/`s4` states, `.dfy-node.dfy-out`,
`.kds-lib`, `.kpr-node.win`, `.ktm-card.win`, `.lsm-card.win`, `.cl-n.on`); the `drop-shadow` on travelling dots (`.ce-pk`, `.cl-dot`, `.dfy-packet`,
`.kds-dot`, the circles in `.lsm-edges`); the 4px halo around the status dots (`.kds-status`, `.kpr-lane.good`, `.kss-good`, `.ktf-dot`, `.gpd-st`, `.lpf-row.after`,
`.lsm-lane.after`) and the end-point ring on the funnel line (`.kfl-pt.end`); the check disc ring (`.lpf-check`); the glows on lit connectors (`.kpr-link b::after`,
`.lpf-dot::after`, `.kss-cut`, `.gpp-seg.lit`, `.lpf-c.lit::before`); and the wide faint under-stroke on lit lines (`.glow` in the support model, design system and decision desk,
`.ce-g`, `.cl-trail.g`, `.kop-glow`, now `display: none`). The decision desk's amber packet and amber connector halo went with the lime ones so the diagram stays consistent;
other amber and blue halos (sprint dots, product-screen blue) were left. Site level: `hifi_shell.html` had no lime glow. The captured stylesheet still carries
`loop-dot` and `loop-node-hit` rules from the old bundle (a glow); nothing on the page uses them.

**Nested cards.** Surveyed with a script (boxed ancestors with a fill, ring or four borders, three levels deep, product screens excluded). Panel, lane, node
occurred in the placement routing, sprint sync, funnel and support model; panel, tile, picture in the transformation board; panel, library, group in the design system.
Fixes: every `.mk-board`, diagram board and `.ksf-panel` is a flat panel (same fill, no ring, no long shadow); lanes lost their boxes and are separated by a hairline in the
column gap (or the row gap when stacked), lane padding is vertical only so nodes line up with the board's own padding; the transformation board's four tiles are hairline quadrants
and the before/after pictures are the cards; the design system library's four groups are hairline columns inside the one library card. Left: panel, surface, product card
in the design system (the white card is a product screen); chips and pills inside nodes; the Dash and Lumio frames.

**Lab grid.** The faint 48px grid behind the lab (`.mk-lab::before`) is gone; plain page surface.

**Sprint sync.** The two Product dots at 47% and 57% are at 45% and 59%; the smallest gap between dots in a row is 99, 11 and 7px at 1440, 390 and 360 wide (the halo was what made them touch).

**Funnel bars** reveal with `clip-path: inset(... round 4px 4px 0 0)` instead of `scaleY`, so the top corners stay round all the way; reduced motion and no script show the final state; the value labels still travel by transform.

**Chrona on a phone: left as it is.** At 390 the compact stage is 358 x 570 and the phone is 326 x 685 with `top: -90px`, so the notch and the last 25px are cut off. Showing all of it
means a taller stage and a new placement of the outcome card, the cursor rest points and the posters, which is the demo's own layout (`chrona.css`, `index.tsx`), not the placement in `build_hifi.py`.

**Padding.** Measured text against its nearest boxed ancestor at 1440 and 390. Raised: the placement routing's route options, amount row, nodes and shared card; the design system's surface header;
the narrow-board padding in the funnel, support model, transformation and placement routing (12px 14px; the flat lanes had made it look like 10px). Judged fine: chips, pills and tags
(17 to 28px high on purpose), the profile card's tag pills, small labels inside the miniature pictures, the 28px step badges.

**Style attributes (bug).** `one_type()` wrote the site font stack, which contains single quotes, into single-quoted `style` attributes, which cut the attribute short.
It now writes the stack with double quotes when the attribute is single-quoted. Affected attributes in the built page: 9 before (8 scaled screens and one amber label in Dash), 0 after.
The scaled screens now keep what followed the font: `display: flex` and the backgrounds, so the LinkAja phones fill their frames (the CTA sits at the foot), the Fiorella menu
tablet and the Dash tablet are full height and the Dash and Lumio laptops show their content where the main pane was blank.

## Design review, three fixes kept (2026-12-12)

A design-only assessment of the built page (screenshots at 1440, 1024, 768 and 390 wide, page measurements, a motion
inventory), then a build of a larger set of changes in PR #49. The owner reviewed them and kept three fixes, with no layout
or other styling changes.

**Kept**
- Direct links. Opening a case by link (`/#komunal`) could leave its hero drawing blank: an IntersectionObserver batch can
  hold two entries (off-screen, then scrolled into place) and `stack.js` read the stale first one. Both observers in `mount()`
  read the newest entry now.
- Client logos. The source marks carry their ink at partial alpha (DANA .47, SOGO .53, Netflix .57), so they read grey beside
  the solid ones. `LOGO_INK` in `build_hifi.py` holds each mark's ink alpha and `level_alpha()` levels the image to it. A new
  logo that looks faint needs an entry there.
- Hover and focus. A case index cell answers as a whole: its number turns lime on hover and on keyboard focus. The wordmark
  has a hover state. The availability link and the contact links ease at the nav's .2s.

**Built, reviewed and not taken.** These stay as they were: the heroes (headline, one line, the stack; a strip of real screens
under the text was tried), the lime accent (narrowing it to outcomes and one action was tried), the profile card (unboxed on
the grid, with the case index before it on phones, was tried), where the page lands when a case closes, motion tokens, the
Earlier work caption size, and a set of access changes (tap targets, contrast on the Komunal rejected rails, seal shimmer and
rabbit under reduced motion). The tried versions are in PR #49's history (742c7bd, b9f9292, 7be1d5f).

**Checked** in headless Chromium only (not Safari, Firefox or a device): 24 of 24 direct-link loads draw the hero, with normal
and reduced motion; page height and the position of the top bar, headline, profile card, index cells, clients strip, case
sections, contact and footer are identical to the page before the change at 1440 and 390; no console errors or failed requests.

## The whole site in the new direction (2026-12-29, open, not live)

Nine pages built in `design/next/` from the landing and project page chosen below: the landing, seven project pages and About.
The live site (`index.html`, `assets/`) is untouched. Open `design/next/site/index.html` through a local server to read it.
Preview: the artifact "Portfolio, new site preview" (slug `fb0dea37-ea29-40f9-a101-f6698e433105`,
https://claude.ai/artifact/Y15FFGKtVe6mZKSWfoTZ1N, private), which is `site/` as it is plus one search tag per page. Update
it in place after a build. Whether its page-to-page links work inside the viewer has not been checked.

- **How it is built:** `python3 build.py` writes `site/`. The landing comes from `moodboard/gen_landing.py`, the space station
  from `moodboard/gen_room.py`, and every other page from a `SPEC` in `pages/<name>.py` laid out by `kit.py` (hero, facts,
  summary, up to five parts, next project, contact). Pictures are registered by `pics.py` in `pics.json`; sources are
  `shots/` (flat captures), `assets/img/` and `mockups/worlds/renders/`. Copy is taken from the live site and the resume only.
- **Pages and order:** LinkAja, Komunal, Dash and Lumio, Independent consulting (Decision desk and Chrona), Restaurant OS,
  Space station, Lab; each ends on the next. About is reached from the bar and the landing. Restaurant OS never names Dash
  and carries no "personal concept" line; the cockpit concept keeps "Personal concept, not affiliated with Garmin."
- **Renders (Blender, `worlds.py`):** three new rooms in the same concrete, `room-dash` (tablet on a cast table, warm lamp),
  `room-desk` (wide screen on a bench, cool light) and `room-cockpit` (phone against a pier), and `band-dash` for the landing,
  which now has five bands. A hero needs bare wall under its headline, so four rooms have a second view with the camera
  shifted sideways (`VIEWS` in `worlds.py`: `kitchenside`, `dashside`, `deskside`, `cockpitside`). The room view is still used
  for the landing's phone crop and the "next project" card.
- **About has no render.** A rendered scene is for the landing and a project's hero. A daylight doorway was rendered, looked
  flat and was removed; About opens on type (`"hero": None` in its `SPEC`).
- **Animate or not:** a looping stageshow demo stands in for a screen only where the flow is the point (LinkAja routing chat,
  Komunal shipped flow, decision desk, Chrona). Drawings build once when they scroll into view. Hero renders and every other
  screen are still. A screen enlarges in a dialog; the button shows on hover, focus and touch.
- **Timelines** (the owner likes chronological UI): the career as bars on one line of years on the landing (a list below
  820 px) and as rows on About, with months from the resume; the board years on Dash and Lumio; table 12 minute by minute on
  the kitchen screen, with the times that are on the captured screens; one day of the e-ink panel as a ruler of half hours.
- **Charts:** the two line charts are one smooth curve over a fading fill, with a tick for each month and a dashed drop at
  the last point. The Komunal funnel is a tapering funnel in five stages, the last one lit, instead of bars. Illustrative
  figures stay marked as illustrative in their captions.
- **Flat kitchen screens** come from the lab prototype (`pass.html`, `station.html`, round 3) at 1366 by 1024, not from a render.
- **Checked** (Chromium only, `tools/`): `check.py` finds no broken link, anchor, missing picture, missing alt, duplicate id,
  second h1 or banned word on any page; `look.js` reports no sideways scroll and no console error on all nine pages at 1440,
  820 and 390, and every screen at 390 and 1440 was looked at; `still.js` finds nothing left invisible with reduced motion
  asked for or with scripts off; the four looping demos mount and change between two frames four seconds apart with no error,
  and a screen opens in the dialog and closes on Escape. **Not checked:** Safari and Firefox, a real phone, the Lighthouse
  scores, and the link-preview image, which is still the live site's.
- **References** (ui-catalogue, looked at, not copied; thumbnails are not in this repo):
  diagrams: [Tuki](https://x.com/TukiFromKL/status/1989691748004573519), [Harsh Singh](https://x.com/haaarshsingh/status/2113295780450587049),
  [Ayush Soni](https://x.com/ayushsoni_io/status/1994736782857089119), [Ava Thiery](https://x.com/ava_thiery/status/1994453232211333521);
  timelines: [Sebastiano Guerriero](https://x.com/guerriero_se/status/2042249935022612725), [erik](https://x.com/flowstated/status/2019882228512354729),
  [Sepide Moqadasi](https://x.com/sepide_moqadasi/status/1993667193666752598), [UFO Timeline](https://ufotimeline.com/),
  [Monalog](https://x.com/monalogco/status/2102024991558525114), [cristian rus](https://x.com/CristianRus4/status/2081354194842497167);
  charts: Matt ([line chart](https://x.com/uixmat/status/2013271851133284763), [funnel](https://x.com/uixmat/status/2025661070547820636)),
  Maxim Kuznetsov ([support analytics](https://x.com/disarto_max/status/2099609107787337930), [request throughput](https://x.com/disarto_max/status/2004607348787306698),
  [cycling widget](https://x.com/disarto_max/status/1995908175673827734), and "Opt-in performance", no link in the catalogue),
  [Mertcan](https://x.com/sitenley/status/2090206983328526418), [Akash](https://x.com/a1x45h/status/2096637936372727883),
  [Flo](https://x.com/flohoeller), [Halil](https://x.com/halil_works/status/1998362663727071576), [James](https://x.com/jmsbaduor/status/1997334274681213123).
- **Profile card (owner asked where it fits, then to restyle it for this site):** on the landing, beside the paragraph
  that sums up the fifteen years, above the career line: the live site's place for it (text, then the card in the last
  columns). `card()` in `pages/home.py`: portrait, name, "Product design leader, Jakarta", Experience, Now, Board, and
  Certified with the live site's seals, which turn one after another and stop with reduced motion. Styling is this
  site's: a plate of the same smoked glass as the bar and the facts panel (`glass("night")`, light under the pointer),
  16 px corners and Mona Sans. The seals are gold, as on the live site: pale metal was tried and the owner asked for the
  gold back, so it is the one colour in the site's own chrome. Left out: the
  three tags (the hero's line says the same) and the card's easter egg, whose text counts three eggs that this site does
  not have. Below 980 px the card goes under the paragraph. About is unchanged. *Checked:* no sideways scroll or console
  error at 1440, 820 and 390; the seals run nine animations and none with reduced motion. Chromium only.
- **Three fixes from the owner's phone (2026-12-30):**
  - *Links to a place in the page glide there* (`html{scroll-behavior:smooth}` in `kit.py`, only without reduced motion).
    Targets still stop 96 px under the bar.
  - *The sideways row of screens on a phone could be pushed up and down*, which cut the top of the shells: `overflow-x`
    alone made the row scroll both ways, and cells that had not yet arrived gave it height to scroll. It now moves
    sideways only (`overflow-y:hidden`, with room inside for the shells' edges).
  - *A screen enlarged* opened wider than a phone. It now opens whole, fitted to the window, and can be made larger up to
    its own pixels: a pinch, a double tap or click, ctrl and the wheel, or the two buttons. Smaller, larger and close sit
    in one row under the picture, so nothing lies over it. `openZoom()` and `setZoom()` in `kit.py`.
    *Checked* in Chromium at 390 and 1440: opens inside the window, every corner can be reached when enlarged, double
    click returns to fitted, Escape closes, no errors. The pinch itself was not tried on a real phone.
  - *A dark panel stood behind the phone in a demo.* It was the demo's own stage. Where a stage holds a phone and no
    window, the stage is now clear, the plate has no shadow, and a phone the stage cuts short fades out at its foot
    (`BARE` and `FADE` in `kit.py`). The posters had the panel baked in; `tools/posters.py` takes it out of the eight
    phone posters. The decision desk keeps its plate where it shows the wide window. Looked at live and as posters
    (scripts off) at 390, and live at 700 and 1440.
  - *Options for the step diagram (open, the owner picks).* `options/flow.py` draws the Decision desk figure five ways at
    phone and wide width: as it is now, A a rail without boxes, B wired cards with a branch, C a run trace with the
    demo's times, D four sources into one plate. The board is the page `flow-options.html` in the preview artifact. The
    site's diagram is unchanged until one is picked. References, from ui-catalogue (pictures not kept here): Database Upgrade Activity Progress Pipeline, Vas (https://x.com/justvasi/status/1998814973435490476); AI Workflow Automation Stepped Process Section, Ashik (https://x.com/AshikArtistry/status/1996837262882230489); Workflow Version History Timeline Popover, Kevin (https://x.com/kvnkld/status/2001312331759055249); Collapsible Nested Workflow Node Animation, nanda (https://x.com/nandafyi/status/2004213111486820795); Dark Mode AI Workflow Automation Canvas, elaya (https://x.com/elayadesigns/status/2005253620019925430); Pipeline Conversion Analytics Card, Maxim Kuznetsov (https://x.com/disarto_max/status/2008230518517608941); Self-Correcting AI Agent Architecture Diagram, Bruce Cao (https://x.com/bruce_CQT/status/2017702095437369707); Workflow Automation Node Cards, Michael Nowak (https://x.com/mnowakdesign/status/2045517222840545399); Interactive Vertical Stepper Timeline Hover Animation, Adi (https://x.com/AdityaSur11/status/2087079068231692436); Sub-Agent Fanout Workflow UI Animation, Jeet (https://x.com/jeetnirnejak/status/2092611495448445101); Deploy Pipeline Progress Card Animation, Alex roy (https://x.com/alexroyhe/status/2060541709243519391); RAG Pipeline, @jeetnirnejak.
  - *Four comments on the landing (2026-12-30).* The profile card is a staff badge laid flat: slot, clip and lanyard drawn
    in the page, a soft glare, gold seals kept. The years chart no longer cuts a name: a short bar is as wide as its name,
    Independent sits on the first lane, and below 980 the list takes over. Company names are in the expanded width and
    roles are smaller and softer, in the chart and the list. On a phone the Komunal picture starts lower with the wall
    carried up behind the words, so the headline clears the phone.
  - *Step diagram, picked by the owner (2026-12-30): A and D.* `d_flow` is now a rail: a mark for each step on one line,
    no boxes, the lit step the only plate; on a phone the rail runs down. The Decision desk figure uses the new `d_many`:
    four sources run into one line of three steps and end in one plate. Both build in when they come into view.
    Looked at on the AI, Komunal, Lab and Restaurant OS pages at 390 and 1440; widths, check and still tools re-run.
  - *Headline and badge, two more comments (2026-12-30).* The glass headline no longer follows the pointer (it still
    drifts with the scroll) and has a few pixels of drawn thickness with a lit top edge. The badge's lanyard was redrawn
    after references: two woven ribbons with stitching meet in a metal crimp, a swivel ring and a clasp go through the
    slot, and the portrait and name are larger. References, from ui-catalogue (pictures not kept here): Optimal Intellect Brand Identity System, Luke Dalton (https://x.com/daltonuiux/status/1988993617898176983); Interactive Badge Personal Portfolio, Wassim (https://x.com/wassgha/status/2000270002088517897); Interactive Profile Pass Card Customization, Josh Grazier (https://x.com/_joshrg/status/2014557519189049651); Lanyard and ID Badge App Icon, Matthew Skiles (https://x.com/matthewskiles/status/2100332985920991451); Interactive ID Badge Designer Portfolio Hero, harini senthil kumar (https://x.com/harinidesignss/status/2059588408952127922); Sam Cheng Personal Site, Sam Cheng (https://x.com/samfcheng/status/2104993779510047203).
  - *Bands and bar buttons, two more comments (2026-12-30).* A band's picture now opens sharp and goes out of focus as the
    next band slides over it (`fold`, driven by the next band's view timeline; browsers without scroll timelines keep it
    sharp). With a pointer and a bar wider than 980, Resume and Get in touch rest as circles and open on hover or
    keyboard focus; on touch they keep their words.
  - *The bar's current link, its arrival, and the badge let go (2026-12-30).* The current link is one lens of clear glass
    that flows to the next link: two capsules on springs joined into one drop, with a lit rim that splits by colour while
    it moves. It is drawn with three.js (`lens/lens.js`, bundled to `site/js/lens.js`, about 530 KB, loaded after the
    page; `npm install --ignore-scripts && npm run build` in `lens/`). Without WebGL the same lens is a CSS plate; without
    scripts the links keep the filled mark of the scroll timeline; with reduced motion it jumps. It cannot bend the page
    behind it, since a canvas cannot read the page. On load the bar's three pieces open from their middle and drop in,
    then the links come up one by one. The badge drops on its lanyard when it first comes into view, swings and settles.
    References, from ui-catalogue (pictures not kept here): Liquid Glass Expandable Tab Bar, rit3zh (https://x.com/rit3zh/status/2125675990101930074); Liquid Glass Tab Bar and Search Morph, Justin.md (https://x.com/JustinPerea/status/2117371349517681069); Liquid Gold Navigation Dock Dark Light Mode, Rafał Staromłyński (https://x.com/staromlynski/status/2016076600987541804); Liquid Metal Menu Navigation Bar, Ali Grids (https://x.com/AliGrids/status/2030554653335986409); Gooey Liquid Tab Bar Micro-Interaction, Sebastiano Guerriero (https://x.com/guerriero_se/status/2092622489784316265); Liquid Metal Chrome Navbar Interaction, Matt (https://x.com/Matthias_Oel/status/2101657149726404774).
  - *Badge from the side (2026-12-30, owner).* The lanyard no longer hangs from above and fades out: it lies flat and runs
    off the right edge of the page, and the badge slides in from that side and settles. `#about` clips sideways, so the
    strap adds no sideways scroll (`look.js` lists the strap's parts under "over"; that is the clipped strap).
  - *Badge tilt and detail (2026-12-30, owner).* The badge rests 3.5 degrees off upright, turned about its clasp. It now
    sits in a clear sleeve with a lit lip, a visible thickness and two shadows; the card has a bevel, a second glare band
    and a fine print grain; the slot has a reinforced rim; the crimp has a rivet and the clasp a highlight.
  - *Lanyard detail, smaller tilt, no entrance (2026-12-30, owner).* The tilt is down to 1.2 degrees. The badge no longer
    slides or drops in; it comes up with the section like everything else. Each ribbon is now drawn in layers: its
    shadow, a darker cut edge, the weave, two rows of stitching, ribs across it and light along its middle. A bar tack
    sews the two down above the crimp, and the lower ribbon carries a breakaway buckle.
  - *Badge back to the hanging one, slides in with the scroll (2026-12-30, owner).* The side lanyard, the tilt, the sleeve
    and the detailed ribbons are dropped: the badge is the upright one hanging from above again (as of the "lanyard
    redrawn after references" note). It slides in from the right as the page is scrolled, tied to the scroll with a view
    timeline, and is home once most of it shows. Browsers without view timelines, and reduced motion, show it in place.
  - *No lanyard, shorter card (2026-12-30, owner).* The lanyard and the slot are off the profile card. The portrait sits
    beside the name instead of above it, the rows are tighter and the card is a little wider, so it is about 450px tall
    on desktop where it was about 620px plus the strap. The glare, the gold seals and the slide in with the scroll stay.
    The strap drawing is still in `home.py`, unused.
  - *Years chart as rows, calmer bar arrival, headline depth head on (2026-12-30, owner).* The years chart was boxes
    floating in lanes, some with a role and some without, one cut at the edge. It is now one row for each job in the order
    they began: name and role in a column on the left, a plain bar on the years beside them, year lines every three
    years, a chevron at the end. Jobs still running fade out to the right. The phone list is unchanged. The bar's
    start-up lost its clip and blur, which made the shadow pop in: each piece now only fades in and settles 10px. The
    headline's depth is pushed straight down, with no sideways offset, so the letters are seen head on.
  - *Teasers on the list of more work, download sign on the resume (2026-12-30, owner).* Each row of "More work" has a
    picture (`PICS` in `pages/home.py`, taken from pictures already on the site). With a pointer on a wide window it
    slides in from the right as the row is pointed at or focused, over the line of dates, which fades. On a touch screen
    or a narrow window, where nothing can be pointed at, it is a small picture beside the name. The resume button shows
    an arrow into a tray; the plain down arrow is kept for "See the work".
  - *Teaser inside the row (2026-12-30, owner).* The teaser floating over the dates read as messy. On a wide window with a
    pointer the row now opens when pointed at or focused, and the picture slides in under the name, inside the row. The
    dates stay. The rows below move down while it is open. Touch and narrow windows keep the small picture by the name.
  - *The door on a phone (2026-12-30, owner, from a phone screenshot).* Cut tall, the door picture showed only the left
    edge of the doorway, so it did not read as a door. Up to 560px wide the picture is now shown smaller, in the upper
    half of the window under the bar, with the whole doorway and wall on both sides; it fades into the ground, and the
    headline and words stand under it. The hero is at least 740px tall there, so a short phone scrolls a little.
  - *Teaser as a banner behind the row; dock fade only when it scrolls (2026-12-30, owner).* The row no longer changes
    height. Pointed at, its picture comes in behind the words across the right of the full width, sliding in from the
    right out of a blur, and fades to the dark ground on the left where the name and the line are. On phones under 380px
    the dock of a project page always faded its last 40px, which cut the last link even when nothing scrolled: the fade
    is now only there while there is more to scroll to (the script sets `.more`), and the dock is placed again once the
    fonts have loaded.
  - *Moving between pages, and a batch of comments (2026-12-30, owner).* Pages cross-fade where the browser has
    cross-document view transitions (`ARRIVE` in `build.py`); the bar's name and buttons hold still through it, and the
    bar's own start-up is kept for a first load or a refresh (`html.came` marks an arrival from inside the site). Every
    project page and About now starts like the landing: picture into focus, headline out of a blur, facts and summary
    rise after. On a phone the door's letters are plain light metal and the picture no longer drifts, since the picture
    inside the letters read as letters cut in pieces. "About me" moved from under the years chart to a button under the
    opening paragraph. About page: thinner bars on the timeline, no drop shadow on the earlier-work pictures (it fell on
    the words under them), and the twelve brands build in one by one, then a slow wave of light passes over them.
  - *The way back, and the wrist dial (2026-12-30, owner).* Inside a project the first piece of the bar is "All work"
    with a back sign, in place of the name (and of the grid sign on the right). The landing remembers where it was
    left, so the button returns to that place in the list; arriving from elsewhere it opens the list at its top. The
    dial on the wrist computer is a real control now: drag it, roll the wheel over it, press it or use the arrow keys,
    and its ridges run past as the pages change. The row of page names stays under it as the labelled way in.
  - *Chrona shows the whole phone, and the bar's links cannot be pushed aside (2026-12-30, owner).* The narrow design
    of the Chrona demo cut the phone above its first row and faded its foot; it is 358 by 736 now with the whole phone
    in it (`design/stageshow/components/ai-chrona`, poster rebuilt). The bundle in `next/site/stageshow` was rebuilt
    from that source; the live site's `assets/stageshow` was left alone and picks the change up at its next build.
    In the bar, the row of links is clipped rather than scrollable whenever every link fits (`.fit`), so the lens
    overshooting the last link can no longer scroll the words out of the pill.
  - *Cockpit screens with phone chrome, pictures that fade in (2026-12-30, owner).* The four cockpit phone screens now
    carry a status bar and the design's own five-tab bar (`next/tools/cockpit_screens.js`, from the private
    `garmin-connect-mono` repo: its 3x viewport renders and the tab bar markup of `mockup/screens/R2-Home.html`). The
    design never drew a status bar, so that one is plain, in the design's type and ink. While a picture downloads, a
    screen in a shell shows a slow sweep of light in its place, and every picture fades in on arrival (`ld-wait`,
    `ld-hold`, `ld-in` in `kit.py`). Dates on the years chart sit above a bar when they do not fit beside it.
  - *The lab has a part of its own on the landing (2026-12-30, owner: "we need to emphasize this section more, since
    i'm into experimenting with AI developing concepts and RnD that can turn into a real product").* Between the work
    and the list: "Lab", one sentence, a button to the lab page and three picture cards (daily brief, shoe tracker,
    cockpit), each opening its part of `lab.html`. The "Lab builds" row left the list of more work (`LAB`, `lab()` in
    `pages/home.py`). The sentence is the owner's own statement; nothing else is claimed.
  - *Every cockpit screen is a whole phone, and the heroes are sharper (2026-12-30, owner).* The three close-ups are now the
    same screens scrolled, with status bar and tab bar, in phone shells (`next/tools/cockpit_screens.js`). The render's
    screen (`worlds/screens/cockpit-home.png`) is the same composed picture. Room renders are redone at 3200 by 2000
    (`worlds.py OUT 1.33334 64 room-…`) and taken in with `python3 next/tools/hires.py OUT`.
  - *A light sweeps across the phone headline (2026-12-30, owner: "yes").* The letters and the door stay where they are; a
    warm band crosses the metal as the page scrolls (`--sc`, in `pages/home.py`). Still under reduced motion.
  - *The highlighted step of a diagram is glass (2026-12-30, owner: "let's add glassmorphism to these highlight chips").*
    One shared rule in `kit.py` for every highlighted box, tag and result: clear glass, bright top edge, a warm light in
    its corner, light text. It replaces the solid cream fill. Bars and dots that carry data stay solid.
  - *The wrist roller is a drum (2026-12-30, owner: "doesn't look like a roller, maybe darken the edges").* Ridges are placed
    by the sine of their angle and lit by how far they face the light, so both sides crowd and go dark; dragging turns
    the drum (`kit.py`, the resting state is in `gen_room.py`).
  - *A graduated blur under the bar (2026-12-30, owner: "a graduated blur like in ios when the user scrolls down").* Three
    layers of growing blur and a dark tint (`.bar-veil` in `gen_landing.py`), in over the first 90 px of scroll, on every
    page. On a phone the links at the foot have the same, turned over. A plain tint when the reader asks for less transparency.
  - *The four rules have pictures (2026-12-30, owner: "too texty without any graphics or icons").* Each rule on the space
    station page is a short title, one sentence and a detail cut from the finished screens that shows it
    (`next/tools/rules.py`, `RULES` in `gen_room.py`).
  - *In the years chart the row under the pointer comes forward (2026-12-30, owner).* The other rows dim to 55%, its words
    grow by 6%, and on the scale the years it covers light up with a line for its exact span. Same for keyboard focus.
  - *The lab page lists all five builds (2026-12-30, owner: "all lab builds should also include the space station and
    restaurant os").* Cards under the hero: Restaurant OS and Space station open their own pages, the other three jump to
    their part. The hero line and facts now speak for the whole lab; the numbers of the daily brief moved into its part.
  - *The Genki Sushi kiosk is redrawn (2026-12-30, owner: "too blurry for an asset, let's recreate it").* `next/tools/genki.py`:
    same layout, words and QR code at 3000 pixels wide, without the caption that was in the picture. The mall name, the year on
    the ticket and the short link were hard to read in the old picture and are the best reading.
  - *Lab in the bar of the landing (2026-12-30, owner: "the navbar doesn't show lab").* The links are Work, Lab, About and
    Contact. Restaurant OS and Space station moved out of the cascade of work and stack under the Lab heading, above the three
    cards, so the bar marks Lab while they are on screen. More work has no link of its own and marks Work.
  - *Genki Sushi and Foodhall in drawn shells (2026-12-30, owner).* The Genki screen sits on a tablet and its ticket comes out of
    a thermal printer (`next/tools/genki.py`). Foodhall is a redesigned self-checkout in a kiosk shell with the order on a phone
    (`next/tools/foodhall.py`); the kiosk layout is new, the products show no brands, and the total adds up.
  - *Descriptions in More work are dimmer than the names (2026-12-30, owner).* `#ABA499`; they brighten while the row is hovered.
  - *The Foodhall kiosk stands upright (2026-12-30, owner: "the kiosk should have a vertical screen").* It reads left to right:
    shop on the phone, pay at the kiosk, order on the phone.
  - *MATA2 is redrawn with three screens in place of eight (2026-12-30, owner: "maybe not that much screen", "you pick").*
    `next/tools/mata2.py`: the film, the showtimes, the paid ticket. The film and its poster are made up, in place of real ones.
  - *The Night Train poster is painted in detail (2026-12-30, owner: "much more detailed", no copyrighted film).* `next/tools/poster.py`
    makes the whole picture in code: sky, moon, mountains, mist, forest, steam train, viaduct. Nothing in it comes from another work.
  - *The twelve brands come in once and then stay still (2026-12-30, owner: "initial startup animation, not continuous").*
  - *Footer: four options on a board, nothing chosen (2026-12-30, owner: "give some options for the footer before building").*
    `mockups/worlds/moodboard/gen_foot.py`: A the name in glass, B one large address, C a glass panel, D the lit doorway. A is recommended.
    References and credits: `foot_refs.json`.
  - *The headline of the door is clear glass (2026-12-30, owner: "a more transparent effect, like a glass").* The letters used to carry the wall
    blurred and inverted, which read as brushed metal. Now they show the wall itself, a little out of line as glass bends it
    (`moodboard/bake_clear.py`), and light on their bevelled edges gives the shape (an SVG filter on a second, hidden copy of the words, worked out
    once). On a phone the ground shows through and the sweep of light stays.
  - *The years on the landing are a ruler (2026-12-30, owner: "put the year on the left side, style it like a ruler").* Years run down the left edge
    with a tick for every quarter; each job is a glass block beside them, as long as it lasted, so jobs held at the same time stand side by side.
    A needle rests on this month, follows the pointer and reads out the month. Under 1120px of content width the jobs are a list with the ruler
    down its side. `d_career()` in `kit.py`. References from the ui-catalogue: macOS Folder Timeline, Raul (https://x.com/raul_dronca/status/2102715944938418349); Minimalist Personal Portfolio with Hover Previews, bobby giangeruso (https://x.com/_bgian/status/2105434285205541183); Interactive Timezone Converter Widget, diip3sh (https://x.com/diip3sh/status/2069821861836558612); Timer on a ruler, Apple (https://x.com/apple); Playful Onboarding Height and Weight Picker, Aurelien (https://x.com/Aurelien_Gz/status/2017567141847851102); Timeline Version History Rewind Interaction, erik (https://x.com/flowstated/status/2019882228512354729).
  - *The foot of every page is one glass panel (2026-12-30, owner picked option C of the footer board).* The role he is open to, links to every page,
    and three wide cells: email (with a copy button), LinkedIn and resume. `closing()` in `gen_landing.py`; board and credits in
    `moodboard/gen_foot.py` and `foot_refs.json`.
  - *Flat glass letters, and the rows of the years again (2026-12-30, owner: "too embossed", "I like the previous design, just make the year ruler
    more compact").* The bevel is gone: the headline has one hairline of light, a fainter one opposite and a soft shadow. The hidden copy that draws
    the edges now stands beside the headline, not inside it, because one browser cut the background to both and drew the words twice. The jobs are
    rows with bars again, with their dates written out, and a small ruler of years on the left that lights up for the row under the pointer.
    References from the ui-catalogue: Liquid Glass Sphere Typography Motion, James Labi (https://x.com/JameslabiQ/status/2097989273635197268); Moody Dark Botanical Website Footer, Marcel (https://x.com/miltovi777/status/2098526397207654752); Glass you can drag, Janum Trivedi (https://x.com/jmtrivedi/status/1986572630292631861); Refracted Type Motion, Studio Dumbar (https://x.com/studiodumbar); Liquid Glass Edge Vertical Carousel, Marcelo Design X (https://x.com/MarceloDesignX/status/2115889661293822244).
  - *The daily brief and the shoe tracker have rendered scenes (2026-12-30, owner).* Both screens are redrawn from the photographs
    (`next/tools/eink.py`): at the panels' own size, then turned to one bit with Floyd-Steinberg dithering, so greys are black dots. They are lit by
    the room, not from inside (`paper()` in `worlds.py`), in a thin white shell. The brief stands on a block in morning sun, the shoe label on a
    ledge, leaning like the phones do. Tried and dropped by the owner: modelled shoes, the label clipped to a shelf edge like a price tag, a black
    frame and a thick white one. The heart rate of the last run is left out (the photograph cuts it) and the sync time follows the header.
  - *Dark folds behind the summary and at the top of About (2026-12-30, owner's pick from five).* `moodboard/gen_shade.py` is the board; the site's
    own copy is `next/folds.py`. WebGL, runs only in view, one still frame with reduced motion, dim under the words. After "Chromatic Metallic
    Liquid Waves" by Aaron (link in `shade_refs.json`).
  - *All five lab builds are one cascade on the landing (2026-12-30, owner).* The brief, the shoe tracker and the cockpit got wide renders
    (`band-brief`, `band-shoe`, `band-cockpit`) and `STACK` in `pages/home.py`; the three cards are left on the lab page only. A band whose
    `--ft` timeline is not named in `timeline-scope` stays blurred, so the last one points at `--none`, which is.
- **Closed after a last look:**
  - *Lime on the decision desk render.* Not the site's accent: it is the product screen's own colour, like LinkAja's red
    and Komunal's blue. The render shows the same frame as the live demo under it, in the same lime (`#c8f13d` in the
    picture, `#c8f23c` in the demo), so the two agree. The site's own chrome has no accent.
  - *The size of the phones.* Each device is set to fill about the same share of its picture (the two phones stand at
    about half the frame's height), so every screen reads at one size in the bands. No picture shows two devices
    together, so nothing gives their relative size away. Kept.
  - *The landing's arrow.* It stays a sign with no word, which is what the owner asked of buttons. It is named "See the
    work" for screen readers, shows that name beside it on hover and focus, and "Work" stands in words in the bar or the
    dock in the same view.
  - *Widths.* After the chart rework all nine pages were run again at 820 and 390 as well as 1440: no sideways scroll, no
    console error.
- **Open, for the owner only:** the badge
  reads "O pos" because the lab prototype's badge of the captain does (`build/badge-people.js`), so say if that should
  not be shown.

## Scenes in one world: three candidate worlds (2026-12-29, open)

A reset. All nine revamp directions below are parked; only the facts and the case copy carry over. Before any page layout, the
look is settled with a moodboard: the "Three worlds moodboard" artifact (a design canvas, slug `124e85d4-7eb6-40a3-99be-95f13e4b6074`).
Sources in `design/mockups/worlds/`.

- **Idea:** every app is rendered into a scene, like the kitchen screen and the crew wall, so all the work shares one frame and one
  visual language. Every app sits in one imagined place with one set of materials and one light.
- **Art direction:** strong typography, strong layout, glass and shaders stay. "Brutalist" and "bold flat colour" give way to clean,
  organic, futuristic, minimalist.
- **Just the scene (owner's correction):** the screen is a plain thin glass panel. No designed housings or shells around it. The
  work goes into the place and the light. Shipped screens (LinkAja, Komunal) are exact and keep real phone proportions.
- **One frame:** every scene is 16:10 landscape, with the screen inside the middle 4:5 so the same picture crops for phones.
  `worlds.py` prints where the panel falls in the frame; the wide panel sits from 31% to 69% of the width.
- **No people or hands. No logos except on the screens.** Stills first in Blender, motion later.
- **Three worlds:** Daylight (pale plaster studio, one low sun, frosted glass, near white with one accent), Dark glass (black bench,
  wall of smoked glass lit from behind, black and warm white, no neon), Greenhouse (frosted panes with a garden out of focus behind,
  pale stone, water, colour from the backdrop). Each has two test renders from the same camera: the LinkAja home screen and the
  crew wall.
- **Eighteen scenes in the chosen world:** LinkAja; Komunal; Dash table app; Dash captain app; Dash back office; Lumio (CMS and one
  sign); Chrona; Decision desk; Restaurant dashboard; Guest menu; Kitchen screen; Crew wall; Medic; Suit and wrist; Badge; E-ink
  panel and shoe label; Garmin concept; Appsindo. The fire alarm is a state of the crew wall.
- **Redraws:** both e-ink faces, the shoe label and the Genki Sushi kiosk are redrawn from pictures; the other three Appsindo apps
  are shown small at the quality they have. Real e-ink PNG output replaces the redraw if it arrives.
- **Kept:** the gunmetal kitchen and crew wall renders stay as they are in the Lab repo and the LinkedIn posts. Both get rendered
  again in the chosen world.
- **References:** eight per world from the ui-catalogue, credited by creator with a link on each board. The thumbnails are other
  people's work and are not in this repo; `moodboard/credits.json` holds the names and links.
- **Build:** `python3 design/mockups/worlds/worlds.py OUT_DIR SCALE SAMPLES [shot ...]` (needs `pip install bpy`). The moodboard
  pictures are SCALE .66667 and 72 samples, 1600 by 1000. On four CPU cores a full-size shot (SCALE 1, 200 samples) takes about a
  quarter of an hour. `moodboard/gen.py` writes the canvas boards.
- **Owner's pick (2026-12-29):** Dark glass, with the background changed to an industrial, brutalist concrete room that has glass in
  it. Built as a fourth world in `worlds.py`: a cast concrete wall with joints and tie holes, a honed concrete floor, one slot closed
  with glass rods and lit from behind, and a sheet of smoked glass leaning on the wall with the screen leaning on it. Shots
  `raw-phone`, `raw-wide` (night) and `pale-phone`, `pale-wide` (the same room by day, asked for as a comparison). Both are on the
  "Concrete room, dark and light" board of the moodboard; `moodboard/gen_concrete.py` writes it.
- **Catalogue note:** the ui-catalogue has little on concrete rooms (its search reads only titles and descriptions), so that board
  uses four new references and four carried over from Dark glass.
- **Owner's review of the concrete room (2026-12-29):** the direction is right ("a gallery look and feel and a modern timeless
  design"), but the glass in the picture is too distracting. The glass moves out of the render and becomes live interface on the
  page.
- **Gallery room:** the same room rendered bare. No slot, no glass rods, no smoked sheet; the screen leans on the wall itself and
  the tie holes sit above it. Shots `gallery-phone`, `gallery-wide` (night) and `galleryday-phone`, `galleryday-wide` (day), from
  `raw(kind, lit, bare=True)` in `worlds.py`. Board "Gallery room, night and day" (`moodboard/gen_gallery.py`).
- **Live glass:** three page elements, drawn with `backdrop-filter` over whatever scene is behind them: a glass bar (navigation), a
  glass plate (title and facts) and a fluted strip at the picture's edge that shows the next scene through it and crosses the
  picture only when the scene changes. A soft light follows the pointer on the plates; none of it moves by itself, and it all
  stops under reduced motion. Working example: the "Live glass" artboard (`moodboard/gen_live.py`; `test_live.js` checks the
  logic, `shot_live.js` takes pictures of it at 1440, 820 and 390 wide). It was looked at on the canvas; the button press could
  not be driven there, so the night and day states were checked in a plain copy of the same markup.
- **Owner's pick (2026-12-29):** the gallery room with live glass. The rest is archived: on the canvas the three worlds and the
  concrete room boards moved to an "Archive" page, and nothing was deleted. The artifact is now called "Gallery room moodboard".
- **The hall:** a longer run of the same wall for landing pages (`hall(kind, lit)` in `worlds.py`). `hall-row` and `hallday-row`
  show four works leaning in a row (Komunal and LinkAja on phones, the kitchen pass, the crew wall); `hall-empty` and
  `hallday-empty` are the wall alone. The tie holes sit in one row high on the wall, so the wall between them and the works is
  clear for a headline. `worlds.py` prints where each work sits in the frame, and the wall labels page places its captions from
  those numbers.
- **Glass and type board** (`moodboard/gen_heroes.py`, references in `moodboard/hero_refs.json`): four kinds of live glass over
  the same render (smoked, milky, clear, fluted) with their values, three rules (six layers make one plate; corners stay almost
  square; small text sits on glass and only the headline sits on the wall), twelve references from the ui-catalogue with credits,
  and four ways to set the headline.
- **Four landing page studies**, each a fluid page with the site's real headline and one pairing of glass and type:
  the title wall (night row, wide Anybody on the wall, glass bar and a glass plate for the lede); type behind glass (empty wall by
  day, heavy expanded Archivo, a fluted band that follows the pointer and blurs the letters behind it); wall labels (day row,
  Instrument Serif, a small glass caption under each work that links to its case); the glass column (one work at night, a tall
  smoked column that holds a light-weight headline, the lede, the buttons and a short list of work). On phones the plates drop
  below the picture and the wall labels become a plain list. The hero is 16:10 but never taller than the window (it gives up at
  most an eighth of the picture, from the top), and the picture is pinned to the floor, so the headline and the labels keep their
  place on the wall. Checked in plain copies at 1440, 820 and 390 wide and in windows 900, 780 and 600 tall (`shot_heroes.js`);
  `test_heroes.js` runs the pointer handler (the glass light and the fluted band follow the pointer, and both stay still under
  reduced motion). On the canvas the pages were looked at as stills only; the pointer could not be driven there.
- **Not used:** `hall-empty` (the empty wall at night) rendered with a stray strip of light on the floor at the left. It is not on
  any page and its picture is not in `renders/`. Fix the rake light before using that shot.
- **Owner's review of the landing pages (2026-12-29):** "A gallery feel per product or project is what I meant." Every project
  needs its own camera angle or scene on a similar concrete setting, and the landing needs a different look that does not display
  all the products at once. The four studies above moved to a canvas page called "Landing, first round".
- **A room for each project** (`room(kind)` in `worlds.py`, drafts only): the same cast concrete, a different place and camera
  for each project. `room-linkaja` on a ledge, from the right and a little below, by day; `room-komunal` in a corner, from the
  left and above, by day; `room-kitchen` in a niche with its own light, almost square on, at night; `room-crew` on the floor of a
  long wall, low along it, at night; `room-door` and `room-doorday` are a doorway of light and no work, for a landing.
- **Options board** (`moodboard/gen_options.py`, references in `option_refs.json`): the four draft rooms, three landings that show
  no line-up (A the doorway; B one room at a time, with a glass index; C wall text, with one small picture), and eight
  references from the ui-catalogue with credits. Put to the owner as questions; nothing is chosen yet.
- **Owner's answers (2026-12-29), "yes to all":** landing A, the doorway, with the projects following as full-screen rooms on
  scroll; each room takes the light that suits its screen (light screens by day, dark screens at night); one place per project,
  and every scene of that project stays in that place while the camera moves (LinkAja on the ledge, Komunal in the corner,
  Restaurant OS in the niche, the space station on the long wall); headlines in a quiet serif (Instrument Serif) with Hanken
  Grotesk for text, and expanded Archivo retired in this direction; live glass kept to three jobs: the navigation bar, a small
  label by each work, and a fluted sweep when the room changes.
- **Landing A as a working page** (`moodboard/gen_landing.py`, pictures in `landing_pics.json`): the doorway with the headline on
  the wall, a short statement, four rooms and a plain list of the rest. The bar and labels are live glass with the pointer
  light. The sweep is CSS only (`animation-timeline: view()`): a band of ten flutes crosses each room as it scrolls in and is
  off the picture when the room has arrived; without support, or under reduced motion, there is no band. The stage uses
  `overflow: clip`, because `hidden` would make the stage the scroller the sweep is timed against. On pages 820 wide and under,
  the headline and labels sit below the pictures and day labels turn smoked, since they are then on the dark page. Checked on
  plain copies at 1440, 820 and 390 wide (`shot_landing.js`, no sideways scroll), the sweep by scroll position
  (`test_landing.js`) and the pointer light (`test_landing_light.js`), both also under reduced motion.
- **Owner's second answers (2026-12-29), "yes to all":** places for the rest (Dash on a long bench cast out of the floor, Lumio
  at a free-standing pier, Chrona on a flight of steps, the decision desk on a concrete table, the Lab hardware in a row of small
  recesses, Appsindo at the threshold of the doorway; Restaurant OS keeps the niche and the space station the long wall); four
  full rooms on the landing (LinkAja, Komunal, Restaurant OS, space station) and the others listed under "More rooms"; "Enter
  this room" opens the project's own page, where the camera moves to a new spot in the same place for each screen, with the case
  text between the pictures; no accent colour in this direction, colour comes from the screens and the warm light; the gallery
  wording stays ("Walk in", "Enter this room", "More rooms").
- **Later, not now:** the owner expects to rebuild some projects to fit the new direction, and wants that kept until the design
  is final. Do not start rebuilding a project before they say so.
- **Ten places** (`room-bench`, `room-pier`, `room-steps`, `room-table`, `room-recesses`, `room-doorstep` are empty drafts by
  day; `moodboard/gen_places.py` writes the board). Each will take the light that suits its screens once those exist.
- **First project page** (`moodboard/gen_room.py`): the space station on the long wall. `room-medic` (from the right and above)
  and `room-suit` (close, square on, the panel right of centre so the label goes left) join `room-crew`; screens are
  `screens/station-medic.png` and `station-suit.png`, converted from `design/images/lab`. The text is the site's own, from
  `build_hifi.py`. The fire alarm, wrist computer and badge are named on the page as still to come. `gen_room.py` imports
  `gen_landing.py` for the glass, the stage and the sweep, and both read `landing_pics.json`.
- **Wide screens on phones:** under 600 wide a stage holding a landscape screen is 80% of the page width high, not a full
  screen, so the screen is not cut (`WIDEWORK` in `gen_landing.py`); each scene gives the horizontal position to hold.
- **Owner's third review (2026-12-29):** the fluted strip that swept across a room as it arrived is rejected ("the curtain glass
  effect is not that good"); the transition should act on the whole picture. The typeface should look more futuristic, so the
  serif headline face (Instrument Serif) is dropped. The impeccable skill is no longer used on this work.
- **Whole-picture arrival** (`gen_landing.py`, class `arrive` on the stage picture): the picture starts blurred, a little dim
  and slightly enlarged and comes into focus as the room scrolls in (`animation-timeline: view()`, entry 0% to 78%); still under
  reduced motion and in browsers without scroll timelines. `test_landing.js` reads the blur at seven scroll offsets (30 px down
  to 0, and 0 throughout under reduced motion). This is the recommendation, applied to the landing and the room page; the owner
  has not chosen yet.
- **Futuristic type:** sixteen Google faces were tried on the doorway picture (`shot_fonts.js`). Four are offered: Unbounded 300
  (applied as the recommendation: wide, soft, nine weights, clear numerals), Michroma (the family of the space station screens;
  one weight, odd percent sign), Jura (thin, technical) and Anybody at 135% width. Running text stays Hanken Grotesk. Heading
  styles sit in `HEAD` and `H` in `gen_landing.py`, so changing the face is one edit.
- **Comparison board** (`moodboard/gen_iter.py`, page "Motion and type" on the canvas): the four arrivals on a loop (A the glass
  clears; B a full sheet of fluted glass that fades; C the doorway opens, a tall slot widening; D the lights come up), the four
  faces each on the first screen, and eight references from the ui-catalogue. Credits and source links are in
  `moodboard/iter_refs.json`: Ovyon Labs, tejas, aron, Chatto, Loti, Kailash, Manu Arora, chakib. The catalogue does not name
  typefaces, so the type references were chosen by eye.
- **Owner's fourth review (2026-12-29):** the project page "looks too much of a gallery style instead of a product/project
  walkthrough", and the UI should be modern, with rounded edges and glassmorphism, in the same concrete world. This replaces
  "square, not round" from the live glass notes: the bar, the buttons and the list of parts are pills, glass plates have 24 px
  corners and pictures sit in frames with corners up to 32 px (`glass(t, blur, r)` in `gen_landing.py`).
- **Project page as a walkthrough** (`moodboard/gen_room.py`, rewritten; the gallery version is in the history). A glass pill at
  the foot of the window lists the parts and marks the current one with CSS only (`view-timeline` on each part, `timeline-scope`
  on the page); `test_room.js` checks it at 1440 and 390. Wording on this page is plain ("Next project", "Open Restaurant OS",
  "All work"); the landing keeps the gallery wording the owner approved.
- **Owner's fifth review (2026-12-29), the room only at the top:** "You don't need to put the project or the screenshots in a
  gallery scene each time." The rendered scene is for the landing and for the hero of a project page, as on a portfolio or a
  shop's product page. Inside the page the screenshots themselves show and explain the work, and the hero or other pictures may
  fill the width. So the page is now: the room from edge to edge with the headline and five facts on glass; one paragraph; one
  part for each screen (name and reason, the flat screenshot at the width of the page, closer views with one sentence each);
  the rules; sources; the next project, which is the one other place a room appears, as the door to that project. The fire
  alarm's first screen runs from edge to edge of the window (`bleed()`), cut only in its empty red margins; that picture is the
  1000 px capture enlarged to two colours with clean edges, until a sharper capture exists. On a phone the hero is a 4:5 crop.
  The medic and suit scenes and `room-fire` are not on the page any more; they stay as renders.
- **Canvas limit:** a board shows at most 8,000 px of height. `gen_room.py` writes the page and further boards that carry on
  where a row begins (`RoomMid`, `RoomEnd`, `RoomPhoneEnd`; the cuts come from `shot_room.js`).
- **Fire alarm scene** (`room-fire`, `screens/station-fire.png`): the crew wall in the same spot with the same camera, the warm
  light turned low so the red screen lights the floor. Rendered for the fourth review; kept for the landing or a later use.
- **Owner's sixth review (2026-12-29), the bar, the corners and the rows:** "Let's iterate the header or navbar more", "rework
  the corner radius, too rounded", and for the screenshots inside a project: "use parallax effect and showcase them on a single
  line instead of bunching them up like thumbnails, we can create a mock shell or environment, don't use 3d render". Then, while
  that was being built: single elements may be taken from the lab's own pages, "for example the badge", laid flat at a natural
  tilt, and may bleed off the edge of the page.
  - **Bar** (`bar()` in `gen_landing.py`): three pieces on one line, each on its own glass: the name, the links with the
    current one filled, one or two actions. On a project page the links are the parts of the project, so the pill at the foot
    of the window is gone. When the window is too narrow for all three (720 px on the landing, 1120 px on a project page) the
    links drop to the foot of the window as a dock. The mark is CSS only (`view-timeline` on each section, `timeline-scope` on
    the page). The landing's last section is at least 60% of the window tall so that Contact can be marked. Two other bars are
    drawn on the board for comparison: plain words on a hairline that turn to glass after the first screen, and a dock at the
    foot on every size. The owner has not chosen yet.
  - **Corners** (`R` in `gen_landing.py`): 8 px for small parts and pictures, 12 px for buttons and bars, 16 px for cards and
    frames. Pills are gone. A drawn tablet keeps its own rounder corner because it is a device, not a control.
  - **Rows** (`row()` in `gen_room.py`): each screenshot has a full-width row. The screen sits in a shell drawn in CSS (a thin
    frame for a wall screen, a tablet, or no frame for a drawing) on a wall drawn in CSS (seams, tie holes, one warm light, a
    glow in the colour of the screen). A leading screenshot takes the width of the page, never taller than 74% of the window;
    a closer view takes eight columns with its sentence beside it, on alternate sides. Nothing below the hero is a render.
  - **Parallax:** the wall, the shell and the sentence run on `animation-timeline: view()` at different speeds, and the hero
    picture falls back as it leaves. All of it is off with reduced motion, and off in a frame taller than 2,400 px, which is
    how the canvas shows a page (nothing scrolls there, so each row would freeze at a different offset).
  - **Fire alarm on one line** (`.reel`): the four moments stand side by side in a part that holds still (`position: sticky`)
    while the line moves sideways with the scroll. From 900 px wide, with motion allowed; otherwise the four are ordinary rows.
    This is also the horizontal reading of "a single line", shown beside the vertical one so the owner can choose.
  - **Things cut out of the screens:** `moodboard/grab_parts.js` opens a page of `experiments-lab/crew-health` with the lab's
    own stand-in viewer and saves one element with nothing behind it; the five badges it made are in `worlds/parts/`. The Badge
    part opened with four of them on a dark table, the captain's badge cut by the right edge. The seventh review replaced
    that with one badge.
  - **Canvas:** the page is about 19,600 px in a tall frame (17,200 before the wrist computer got a part of its own, 18,500 before the talk screen), so it is three boards at desktop width and two at phone width,
    cut where a row begins and of about equal height (`shot_room.js` writes the cuts, and measures in a tall frame because the
    row sizes depend on the window's height).
  - **Checked:** `test_room.js` at 1440 and 390: each part marks its own link; the wall, shell and sentence of a row have
    different offsets as it crosses the window; the fire alarm line holds at the top and moves 0, half and all of the way;
    with reduced motion every offset is 0 and the line is four rows. No sideways scroll at 1440, 1920, 1024, 820 and 390.
    Scrolling was tested in a local copy, not inside the canvas.
- **Owner's seventh review (2026-12-29), one badge and buttons with arrows:** "don't stack the badges, just show a single badge,
  and the placement didn't show the fingerprint sensor nor the function of the badge with lights indicator", and for buttons:
  "i like the inline buttons with arrow like the one found on iOS UI or material UI".
  - **One badge** (`badge()` in `gen_room.py`): the captain's badge alone, 50% of the page wide. Two small labels name the
    light, and the key with its finger reader.
  - **At the edge, on its cord, captions level** (same day, the owner's next note: "move the badge and clip the corners to the
    edge of the screen for a more natural placement or look, also include the lanyard, and don't tilt the captions"): the badge
    lies against the left edge of the screen, turned 8 degrees (`RZ`), so the edge cuts its lower left corner; the light, the
    key and the reader stay in view. The cord is the one on the lab's `Badge-cord` page, drawn by the page (`CORD`): a clip at
    each end of the top edge and two loops that run off the screen. The captions are no longer inside the turned badge: they
    stand level on the page at the point `proj()` works out for the part they name, with a dot and an upright line. The badge
    drifts with the scroll and no longer turns.
  - **A realistic look, without a render and without an angle** (three notes in a row: "The badge needs to have realistic 3D
    look to it", then "Don't use 3d render", then "Lay flat, don't shoot from an angle"): the badge is still the flat cut-out,
    seen from straight above. Its depth is drawn by the page with what a thing on a table has. A bevelled edge is bright where
    the light comes from (upper left) and dark opposite (`.bdg-edge`). Glass lies over the face with a soft glare that
    slides as the page scrolls (`.bdg-glass`; a hard-edged glare was tried first, and the owner chose the soft one: "Keep a soft
    glare for the badge"), and the face has a fine grain. The key is set into the face (`.bdg-cap`). Three
    shadows under the badge say how thick it is: a tight one, a short one and a wide soft one, all falling down and right
    (`.bdg-sh`). The light glows onto the name plate below it and onto the table above the top edge, in the colour of the
    state (`.bdg-sp`). The cord is shaded as a round braided cord with its own shadow, and the table has a soft pool of light
    under the badge so the shadows can be seen. A version turned in space with CSS 3D (38 degrees, with stacked slabs for the
    side) was built first and dropped on the third note; it is not in the code.
  - **The light works:** the three parts of the light are drawn by the page over the cut-out, at the places measured in the
    lab's page (the light at 2.78% and 4.35% of the badge, the reader at 79.94% and 42.03%). Beside the badge the six states
    from the lab's `Badge-lights` page are a group of radio buttons: Ready, You talk, Someone talks, A voice waits, Alarm,
    Charge it. Choosing one lights the badge (`:has(:checked)`, no script). Blue moves and red flashes, as in the lab, and both
    hold still with reduced motion. Before anyone chooses, "You talk" is on show. The reader's print turns green in that state
    only, because the key reads the finger while it is held. On a phone the states are a grid of two columns under the badge,
    so the badge stays in view while one is chosen.
  - **Sharper pictures:** the lab's pages can be drawn again at any size, so `grab_parts.js` now also takes whole pages at
    twice their size: the four fire alarm screens and the three badge drawings, among them a new one for the finger reader
    (`worlds/parts/d-*.png`). Only `badge-ryanto.png` of the five cut-outs is in use.
  - **Buttons** (`button()`, `cell()` and `icon()` in `gen_landing.py`): three kinds. The main action is filled, one to a
    screen, with its arrow after the words. An inline action is the words and an arrow with no box. A row is a whole line
    with the arrow at its far end, alone under a card or in a list. The arrow says where the press leads: a chevron for
    further in, a chevron before the words for back, an arrow down for further down the page, and an arrow up and to the
    right for leaving the site (drawn, not used yet). On the landing: "Walk in" with an arrow down and "Get in touch" inline
    beside it, each room label ends in the row "Enter this room", and every line of More rooms has a chevron. In the bar:
    "All work" with a back chevron and "Next project" with a chevron. The arrow moves 3 px on hover.
  - **Checked:** `test_room.js` chooses each state and reads which parts are lit (none, www, bbb, -w-, rrr, a--), the reader
    (green only for "You talk"), and the arrow keys. The earlier checks still pass. No sideways scroll at five widths.
  - **Board** (`moodboard/gen_buttons.py`, "Buttons with arrows, and one badge"): the three kinds, the four arrows, before
    and now, what changed in the Badge part, and twelve references with credits (`btn_refs.json`): eight designs and four app
    screens.
- **The wrist computer on its arm, with no frame (2026-12-29):** the owner's note: "let's move to the wrist computer and give it
  the same treatment, exclude the frame and bring out the arm into the edge of the page". The Spacewalk part showed the lab's
  drawing of the arm inside a drawn frame; that row is gone and `wrist()` in `gen_room.py` takes its place.
  - **Two cut-outs:** `grab_parts.js` takes the arm of the suit from the lab's `Wrist-arm` page with the computer hidden and
    nothing behind it (`wrist-arm.png`), and the computer by itself once for each page the dial turns to (`wrist-time`, `-body`,
    `-outside`, `-job`, `-back`), all in `worlds/parts/`. The page lays the computer on the arm, so it can put shadows between
    the two.
  - **Placement:** the arm lies flat, seen from straight above, turned 4 degrees (`WZ`), and comes in from the left edge of the
    screen, which cuts its sleeve. In a wide window it is 94 percent of the width, so the glove ends near the right edge. On a
    phone it is wider than the screen, so the computer can be read and the right edge cuts the glove.
  - **Depth, drawn by the page as on the badge:** the arm has a shadow on the table and is shaded as a round sleeve, lighter
    along the top and dark along the bottom (`.wst-round`, masked with the arm's own picture). The computer has three shadows
    falling on the arm, a bevelled edge, glass with the same soft glare set into the housing, two raised keys and a dial shaded
    as a roller.
  - **The dial works:** under the arm, "Turn the dial to see a page" has the five pages, Time, Body, Outside, Job and Way back.
    Choosing one changes the screen on the arm and the sentence under the row. It is the badge's mechanism: radio buttons and
    `:has()`, no script, and the arrow keys work.
  - **Captions:** four, level, each with a dot and an upright line, placed by `projw()`: the strap, the keys, the dial and the
    large type. On a phone two of the lines are longer so that captions on one side stand clear of each other.
  - **Checked:** `test_room.js` at 1440, 390 and 1440 with reduced motion: each of the five choices shows its own page and its
    own sentence, and the arrow key moves to the page before. The arm starts left of the screen at both widths. No sideways
    scroll at 1440, 1920, 1024, 820 and 390. Looked at on the canvas after the update; choosing a page was tested in a local
    copy, not clicked on the canvas.
- **The voice sample, with its graph moving (2026-12-29):** the owner's note: "I need the audio or voice UI sample with the
  audio graph animated". The sample is the lab's `Crew-iPad-talk` page, the crew wall while Ryanto holds the key and talks to
  Okafor. It is the first row of the Badge part, after the badge itself, in the same drawn wall shell as the other screens.
  - **The picture has no graph in it:** `grab_parts.js` (`VOICE`) takes the page at twice its size with `svg.voice` hidden
    (`parts/d-talk.png`), and prints where the graph and the count stand, which `VBOX` and `CBOX` in `gen_room.py` repeat.
  - **The page draws the graph:** `voice_strip()` uses the lab's own sum (`voicePath` in the lab page: columns of 3 px, 3 px
    apart, mirrored round a middle line, colour `#7fd3e6`) to draw one strip of 343 columns, and `.vox` shows 93 of them. The
    strip steps two columns to the left every 80 ms, the lab's speed, with `steps()` and no script. One round is 250 columns,
    ten seconds; the last 93 columns repeat the first 93, and the voice drops to the middle line at the join, so the loop has
    no jump. The window is cut to a point at both ends with `clip-path`, where the lab shrinks the columns one by one.
  - **The count follows:** `parts/d-talk-count.png` is the lab's count from 0:00 to 0:09 as one strip, stepped once a second
    in time with the graph. It starts again at 0:00 with the loop, which a real call would not do.
  - **Still when asked:** with reduced motion nothing moves and the screen reads 0:04, as the lab's own picture does.
  - **Checked:** `test_room.js` reads the strip two seconds apart at 1440 and 390 (it moves, and the count matches) and with
    reduced motion (0 columns, 0:04). No sideways scroll at 1440, 1920, 1024, 820 and 390. Looked at on the canvas, where the
    row is in the last board of each width.
  - **Open:** the wrist computer has a voice sample too ("Talking. Just answer." over the open page), not shown yet.
- **The landing, second look: research only (2026-12-29):** the owner's notes on the doorway landing: "we only need one large
  hero/landing", "the small left corner card below it made it look weird", the project pictures "are competing with it with
  full immersive image", "maybe made the height shorter, with cascading projects underneath", "the button sizes and stylings
  looks competing with each other, let's minimize text on the buttons and explore with icons instead of texts", "is it still
  possible using a round button next to the rounded buttons?", and "research first". Nothing is built into the landing yet.
  `moodboard/gen_land2.py` writes the board "The landing, second look" (canvas page "Landing: the doorway", beside the landing).
  - **The door without its plate:** the sentence stands on the wall under the headline, Walk in is a round arrow that points
    down, and Get in touch is said once, in the bar. Every piece of the bar is 44 px high.
  - **Three ways to lay the projects under it,** drawn at half size with the real pictures: A, the cascade (sheets with the
    name on the top line and a 21:9 picture, each sliding over the picture of the one before so the names pile up; sticky only,
    no script; my pick), B, one list of all ten projects with the line in the middle of the window open, C, two columns with
    the right one starting lower.
  - **Buttons, a sign or words and not both:** three sets shown on the bar of a project page and on the door. 1, round signs
    beside rounded words (my pick: round has one job, a sign with no words that moves you, and it repeats the round holes in
    the wall), 2, one 12 px corner for everything, 3, everything round. A table lists which words become signs; Get in touch
    is the one button that keeps its words.
  - **References:** seventeen from the ui-catalogue, credited on the board and in `moodboard/land2_refs.json` (the stills are
    on the canvas only, not in this repo).
  - **Open:** which layout, which set of buttons, whether More rooms stays a separate list, whether the sentence between the
    door and the first project stays.
- **The landing rebuilt from the second look (2026-12-29):** the owner chose the cascade and asked for changes: "maybe we can round
  the buttons more so it matches the circle buttons", "the cascade looks good, but maybe shorten it further and make it full
  width, it's a bit weird since it doesn't have any text on the image", "build everything else according to your
  recommendations", "add icons to relevant buttons such as get in touch could get an email icon", and on the kitchen picture,
  "the kitchen galley you took was from a 3d render", "put the flat kitchen screen and 3d render it".
  - **The door** is the only picture that fills the window. Its plate is gone: the sentence stands on the wall under the
    headline, and one round arrow leads down (it says "Walk in" when pointed at).
  - **The cascade** (`band()` in `moodboard/gen_landing.py`): each of the four projects is a band the full width of the page,
    three times as wide as it is high (a third of the door at 1440 by 900), with its name, sentence and role on the wall. The
    whole band is the link. The top 72 px hold the name and a round arrow; the next band slides over the rest and stops one line
    lower, so the names pile up under the bar, and the pile leaves as one piece. Sticky only, no script; each band carries a
    margin as high as the lines under it, taken back by the next, so the pile is not broken up as it leaves. In a window under
    700 px high the bands simply follow one another.
  - **Wide cuts of the rooms:** the bands needed the work right of the middle and the wall free on the left, which the 16:10
    pictures did not give. `worlds.py` takes a new shot, `band-<room>` (3600 by 1200 at full size; the lens and how far the view
    is moved are in `BANDS`), from the same rooms and lights: `renders/band-linkaja`, `band-komunal`, `band-kitchen`, `band-crew`.
    On a phone a band is taller (128% of the width) and uses the 16:10 picture, cut at the work; night rooms get a veil at the
    top so the words read over the niche.
  - **The kitchen screen:** `screens/kitchen-pass.png` was itself a picture of an earlier 3D render of the screen, so the room
    showed a render inside a render. It is now the flat pass screen taken from the lab's own page at 1366 by 1024, and
    `room-kitchen` was rendered again with it.
  - **Buttons:** two kinds, both 44 px high and fully round. `sign()` is a round button with a sign and no words; it only moves
    you (down, on, to all work) and shows its name when pointed at. `word()` is the one button with words, Get in touch, filled,
    with a letter before the words. The pieces of the bar are the same height and as round. Rows keep their chevron.
  - **Project page:** All work and Next project in the bar became two round signs (four squares, and an arrow that says
    "Next: Restaurant OS"); four squares and not a back arrow, because a back arrow beside a forward one reads as previous and
    next. The card for the next project is one link with a round arrow. On a phone Get in touch is a round letter. The first
    picture of the page is unchanged.
  - **Checked** with `test_landing.js` and by eye at 1440 by 900 and 390 by 844: the pile sits at 76, 148 and 220 px (68, 128,
    188 on a phone) when the last band arrives, the bands do not stick in a window 600 px high, and every button and piece of
    the bar is 44 px high (the dock of links on a phone is 50). The words against the wall (`test_band_contrast.js`): the
    role line on the Komunal band was 2.8:1 on its shaded wall, so the day bands now lift the wall under the words with a
    pale veil (`VEIL`, .52 for Komunal, .2 for LinkAja; top down on a phone), and every line is 5.6:1 or better at both
    widths. `shot_cascade.js` takes the window at several scroll stops. Not checked: a real phone, Safari, a screen reader.
  - **Open:** whether the paragraph stays between the door and the first band; whether the six other projects get bands when
    their rooms have work in them; the door on a phone still has its words under the picture and not on it.
- **Typeface pairings (2026-12-29):** the owner asked to "see some typeface pairings". Board `moodboard/gen_pairs.py`, page
  "Typeface pairings" on the canvas. Six pairs of a heading face and a text face, each set on the same real pieces of the
  landing (bar, door, paragraph, the Komunal band, three rows, the foot) at three quarters of their size; the pieces come
  from `gen_landing.py` and only the faces, weights and heading sizes change, through variables on each sample.
  - A. Unbounded with Hanken Grotesk (on the pages now). B. Unbounded with Plus Jakarta Sans. C. Mona Sans, wide (wdth 125)
    for headings and regular for text (my pick). D. Funnel Display with Funnel Sans. E. Geist for everything. F. Archivo
    wide and heavy with Switzer, the pair of the live site (Switzer is not on Google Fonts: the board loads the site's own
    variable file, `assets/fonts/2a46d02291560d57.woff2`, added to the canvas).
  - The other eight faces load from Google Fonts. Nothing is decided: the pages still use A.
  - **Not checked:** phone widths, and how each face holds up in the long text of a project page.
  - **References** (`moodboard/gen_typerefs.py`, credits in `type_refs.json`, second board on the same page): the owner asked
    to "pull up references from ui-catalogue for typefaces pairings". 37 designs looked at, sixteen kept, in a lead and three
    groups: one family for both jobs (six; backs C and E), a wide face for the name and a plain one for the rest (six; backs
    F, C and the structure of A and B), and a second voice in mono, serif or handwriting (three; none of the six pairs).
    Findings: of the four boards that name their faces three use one family; a wide face only ever sets a name or a headline;
    on a full picture the heavy wide headline takes over and the medium one does not. No reference uses a light, soft, wide
    face like Unbounded at 300, and none is a portfolio on dark room pictures. The catalogue is searched by its words and few
    entries name their faces; site references are one frame of a video. The stills live only on the canvas.
- **Hero: wide type in glass (2026-12-29):** after the references the owner wrote "a wide bold typeface for the hero and add
  glass effect will be cool i think", then "like jesko jets design on your board", then "don't split it up, just the typeface
  effect". So: the headline stays one block (no words on either side of the door, no new render), set wide and bold, and
  made of glass. Board `moodboard/gen_glasshero.py`, third board on the page "Typeface pairings".
  - **How the glass is made:** a second copy of the door picture lies exactly over the first, changed by a CSS filter and cut
    to the letters with an SVG `clipPath` of `<text>`; an edge of light, a sheen and a soft shadow are drawn from the same
    letters; the real `h1` stays for screen readers. A first try with `backdrop-filter` cut by the same clip path lost its
    cut inside a rounded, scaled frame in Chromium (it filled the box of the text), so it was dropped.
  - **Three kinds of glass:** smoked (blur, then invert .84 with hue turned back: pale letters on the wall, dark letters in
    the doorway, so the headline may cross the light; my pick, two lines at 96 px), clear (blur and brighten only; must stay
    on the wall, three lines at 78 px) and frosted (heavier tint).
  - **Three faces:** Mona Sans wdth 125 weight 700 (my pick: the bold of pair C's family, nearest to Jesko Jets), Archivo
    wdth 125 weight 800 (live site), Unbounded 700. A phone frame (390 by 720) sets the headline in four lines on the picture;
    the landing as built puts the words under the picture on a phone, so choosing glass changes that.
  - **Checked** (`test_glass_contrast.js` then `test_glass_contrast.py`, Chromium, against 3:1 for large type): smoked 5.2:1
    on the wall and 4.2:1 in the doorway, with about a tenth of the letter area in the doorway under 3:1 at the edge of the
    door; frosted 4.4:1; clear 2.8:1, under the level. **Not checked:** Safari, Firefox, a real phone, the headline while the
    page scrolls, and a responsive build (the board uses fixed sizes at 1440 and 390; line breaks are set by hand).
- **The glass headline and Mona Sans, built into the landing (2026-12-29):** the owner answered the four questions of the
  glass board with "cool, go with your recco". Decided: smoked glass, crossing the doorway; Mona Sans for the whole site
  (wide and bold for the headline, wide for headings and names, regular for text; this closes the typeface round, pair C);
  on a phone the headline stands on the picture, not under it; build it into the landing.
  - **How it is made now** (`moodboard/gen_landing.py`, `hero()`): the headline is real text. It carries a second
    picture, `renders/door-glass.jpg`, cut to its letters with `background-clip: text`; the letters are transparent with a
    thin light stroke, a sheen and a drop shadow. The second picture is sized and placed by `calc` from the same numbers
    as the door's `cover` (`--P`, `--PW`, `--f`), so at rest the two lie exactly over each other (measured: 0.0 px off at
    four windows). First it sat on a wall-sized box with `cover`; it moved to the headline so it can travel (see parallax).
    `moodboard/bake_glass.py` makes the second picture from the door render (blur, then the invert, hue, saturate and
    contrast numbers of the board's smoked glass, at half size, 14 KB). This replaces the board's SVG clip path, which
    needed hand-set lines and fixed sizes. The headline wraps by itself: two lines from about 700 px wide, four on a phone.
  - **Fallbacks:** without `background-clip: text` the headline is plain pale text; before the glass picture loads the
    letters are a flat pale grey; with reduced motion nothing moves.
  - **Motion:** the words come into focus once when the page opens (blur 22 px to 0 and fade, 1.1 s). Under the pointer the
    letters catch a light, through the same `data-glass` handler as the bar.
  - **Parallax on the headline (same day):** the owner asked: "Make headline have parallax effect so the light can reflect
    and refract on the glass text." Three things move. Parallax: the wall lags the page by 16% of the scroll, so the
    letters travel over it. Refraction: the picture inside the letters moves 23%, and 3cqw sideways, so what the glass
    shows slides against the wall behind it. Reflection: a warm streak with a bright core lies on the letters beside the
    door and crosses the headline as the page scrolls. The pointer adds to all three (`--mx`, `--my`: the headline shifts
    up to 8 px, its picture 18 px the other way, the streak 7cqw). Scroll is read by a small script (`SCROLL_JS`) that
    sets `--sc` on the door, 0 to 1; a CSS scroll timeline did it first, but my check of the canvas drew the phone board
    at the end of the timeline, with the picture pushed down, and the script also works where scroll timelines do not
    exist. Reduced motion: nothing moves. `test_glass_parallax.js` shoots three scroll and three pointer positions.
  - **Smoked plates (same day):** the owner: "check on the buttons glass effect, some are black". The smoked tint was a
    58% black, so on a dark wall a round button or a bar pill drew darker than the wall, as a black disc. Now the tint is
    a dark grey (`rgba(48, 46, 43, .62)`), with a lit top edge (`SHEEN`), a clearer rim, and `--back` on the backdrop
    (`contrast(.6) brightness(.8)`), which pulls what is behind towards a dark grey: a dark wall comes out a little
    lighter, a pale floor much darker. Words on the phone dock over a pale room: contrast 5.6 (lowest 5%: 4.5), measured.
    It applies to every smoked plate in `gen_landing.py` and `gen_room.py`.
  - **The black button was a stuck hover (same day):** a screenshot from the owner's phone showed the round button of
    the LinkAja room solid black beside a glass one. On a phone a tap leaves `:hover` on what was tapped, and the hover
    style fills the button with `--solid`. The hover rule now sits in `@media (hover: hover)`, and `:active` gives the
    press its answer. A headless tap does not leave `:hover`, so `test_touch_hover.js` forces it: in a phone context the
    button stays glass, in a desktop context it turns solid. Not checked on a real phone.
  - **Role line (same day):** the owner, on the same screenshot: "The role typeface is too similar to the title typeface".
    The line with the role and years was the text face a size down, in a softer colour. It is now the narrow cut of
    Mona Sans (`FACT`: wdth 80, weight 500, 14 px, 13 on a phone; 15 in the list of more rooms), so the page uses three
    widths of one family: wide for names, regular for text, narrow for facts. Open: whether "title" meant the sentence
    above it or the project's name, and whether the fact labels of the project page should take the narrow cut too.
  - **Role line, references and five ways (same day):** the owner then asked for references from ui-catalogue "on how to
    do this subtitle or subheader". Board `moodboard/gen_sub.py` ("The role line: references and five ways", first page of
    the canvas; credits in `sub_refs.json`, the stills only on the canvas). Ten designs kept of 24 looked at. What they
    say: none sets the fact as a plain line under a sentence, which is where ours sits; they put it on the name's line,
    straight under the name, or in a column or table of its own; in one face it is smaller and grey; a second look is a
    mono (ruled out here) or a box. Five ways drawn on the LinkAja band at a 1440 window and on a phone, with the top
    line of the next band over the foot: A under the sentence in the narrow cut (what is built), B on the name's line in
    the text face, small and grey, and under the name on a phone (my pick: the stacked bands then say name and role),
    C under the name in the narrow cut, D the role in a chip of glass, E two rows with labels (runs into the picture on a
    phone; better for the top of a project page). Nothing is built from the board yet: it waits for the owner's choice.
  - **Pressed row runs edge to edge (same day):** the owner, on a phone screenshot of "More rooms" with the Dash row lit
    only as wide as the text: "The selected or active state needs to be edge to edge or full width". The lit state of a
    row (`.rest-row`) now fills the full width of the window (a spread shadow of the same tint, cut to the row's height
    with `clip-path: inset(0 -100vmax)`), while the thin lines between rows stay as wide as the text. It shows on press
    and on keyboard focus, and on hover only where a pointer can hover, so it no longer stays lit after a tap. Checked
    with the state forced at a phone size and at 1440 wide; no sideways scroll. Not checked on a real phone.
  - **The room is for the renders only; new copy (same day):** the owner: "Ditch the room concept, what I meant was for
    the render only. And let's come up with new copies given the context on my original website contents". This
    reverses the earlier "gallery wording kept". The concrete rooms stay as the pictures. The words no longer call a
    project a room: "Walk in" is "See the work", "Enter this room" is "Read the case study", "More rooms" is "More work".
    New copy on the landing, every line taken from the live site (`index.html`) or the Lab entries in `build_hifi.py`,
    nothing invented: the paragraph after the door ("Fifteen years across four companies..."), the four bands
    (LinkAja: self-service and the 80% cut, then the home screen; Komunal: one design system and one sprint, then 43% to
    55%; Restaurant OS: three screens, the AI proposes and a person decides; Space station: each person chooses what the
    others see), the six rows of "More work" (Dash with 30+ chains and about 200,000 diners a month and the board seat,
    Lumio, Chrona, Decision desk, Lab hardware, Appsindo with its four clients) and the closing line ("Open to a Head or
    AVP of Product Design role in Jakarta."). On a phone the sentence of a band now runs under the round button, and the
    Komunal sentence is kept to two lines so its role line stays off the picture. Open: the headline and its sentence
    are unchanged; whether the availability also goes in the hero; the project pages' copy waits for the rebuild.
  - **Critique by a design manager (same day):** the owner: "Critique the design, deploy a design manager for this". A
    separate agent, briefed with the pages and not with opinions, looked at the landing, the space station page and the
    live site at 1440, 390 and 820 wide. Verdict: better looking and a quarter of the length of the live site (304 words
    against 1,175), but weaker for the goal, because it sells craft more than leadership. Findings, most serious first:
    (1) the first screen names no role, city or aim; the "open to" line is at the very end, where the live site has it
    in the first screen; (2) two of the four bands are lab work while Dash and Lumio, the strongest leadership evidence,
    are list rows; (3) in a band the outcome is a caption and the role the smallest text, and "One design system and one
    sprint" can be read as "it took one sprint"; (4) "four companies" against five named employers, Lumio without dates,
    the board years overlapping two jobs unexplained, three names for personal work; (5) one way to make contact, no
    resume or LinkedIn; (6) the bar's order (Work, Lab, About, Contact) is not the page's, "Lab" leads to "More work",
    and two items light at the end; (7) on a phone the dock covers the last button by 14 px and the project page's bar
    cuts "Badge"; (8) the project page shows its thinking ("Four rules") 94% of the way down; (9) its screens are about
    35% of their size on a phone and cannot be enlarged, and its 25 pictures all load at once; (10) the stack of bands
    switches off under 700 px of window height, which a phone's toolbars can cross; (11) letters of the headline over
    the doorway fall to 1.3:1 to 3.5:1 against their surround; (12) the focus ring on "Get in touch" is 1.05:1 to
    1.54:1, the dock's links are 40 px high, no main landmark or skip link, the title is still "The doorway". It
    challenged two settled decisions: the door hero carries no information about the person, and the phones are too
    small in the LinkAja and Komunal pictures to tell shipped work from lab work. Not acted on yet: it waits for the
    owner. The agent's measurements are its own; (6), (10) and the title are confirmed in the generator.
  - **Acting on the critique (same day):** five questions, the owner: "yes to all". Built in `gen_landing.py` and
    `gen_room.py`, on the canvas as version 1798553182.
    - *Plain fixes (findings 5, 6, 7, 10, 12).* Contact: the foot of both pages is one block, `closing()`: the "open to"
      line and three rows, Email with the address, LinkedIn, Resume (PDF); the home bar gets a glass "Resume" pill beside
      "Get in touch" from 980 wide. Bar: Work, More work, Contact, in page order; the lit link follows one line across
      the middle of the window (inset 50% 50%), so one is lit at a time, and Contact is lit at the end. Phone: the dock
      uses `100dvh` and the safe area, its links are 44 high, and the closing has room under it (dock top 704, last row
      ends 668 at 390 by 780); the project bar on a phone shows the name and "Get in touch" with its words and no bare
      icons; its dock fits at 390 (355 of 364) and fades at the edge under 380, where it scrolls. Stack: on from 520 px of
      window height (was 700), so 1366 by 650 and 375 by 553 stack; the phone layout of the bands starts at 640 wide
      (was 820), so 820 wide gets the wide bands (page 4,340 tall, was 7,322). Access: the ring on "Get in touch" is pale
      on the dark page, a skip link, a main landmark, a real page title; on the project page the fact labels are paler
      and the badge's three notes sit on small dark plates.
    - *Hero.* Under the headline: "Product design leader in Jakarta, open to Head or AVP roles. Fifteen years across
      fintech, enterprise and consumer platforms." (the live site's first screen says the same things).
    - *Bands.* The name is a label with the role beside it (20 px wide cut, role 16 px regular; on a phone the role is
      the second line of the strip, 13 px), and the outcome is the large line (30 px at 1440, 19 px on a phone).
      LinkAja: "Self-service flows cut customer-service cost by up to 80%, for 70M+ users." Komunal: "Three teams on one
      design system and one sprint. Deposit completion rose from about 43% to 55%." The role is no longer in the narrow
      cut, in the bands or in the list. Measured on the pictures: role 5.4:1 to 10.5:1, outcome 8.5:1 to 11.1:1 (means).
    - *Timeline.* The live site counts Dash and Lumio as one company, so the list has one row, "Dash and Lumio" ("The
      product company I founded...", "Founder and director, VP of Design, 2016 to 2024. On its board as commissioner
      since 2021."); the paragraph after the door names the four ("a software house, the product company I founded, an
      e-wallet used by 70M+ people and a regulated fintech") and adds the board seat and the consulting. Personal work
      is "Lab" everywhere; "Lab hardware" is "Hardware builds"; Appsindo has its title in full.
    - *Kept as it was:* the two lab bands (Dash and Lumio move up when their renders exist); finding 11 (letters over the
      doorway); findings 8 and 9 (the project page's order, and its screens on a phone) wait for the rebuild; the hero's
      arrow has no word beside it; the project page's dock still lies over the facts on the first screen of a phone.
      The board "The role line" was not redrawn: `gen_sub.py` now draws its five ways with the new band styles.
    - *Open:* the site says founder and director to 2024 and LinkAja from 2021; the page does not explain the overlap.
      Whose products Chrona and the decision desk are. "and PM oversight" in the Komunal role.
    - *Checked:* Chromium at 1440 by 900, 1366 by 650, 820 by 1100, 390 by 780, 375 by 553, 360 by 640; the tests
      `test_touch_hover`, `test_glass_landing`, `test_landing`, `test_glass_parallax`, `test_room` pass; the canvas draws
      both pages. Not checked: Safari, Firefox, a real phone (so `dvh`, the safe area and the 520 line are untried there).
  - **Answers, darker glass and tracking (same day):** the owner: "Chrona is my own product, I stepped back on an
    advisory role during my tenure at linkaja and Komunal, yes restore pm oversight. Yes darken the letters and I think
    they're too tight together, check the kerning and tracking". On the canvas as version 1798553886.
    - *Copy.* Chrona's role is "My own product, 2025 to now". Dash and Lumio: "Founder and director, VP of Design, 2016
      to 2024. From 2021 I stepped back to an advisory role, as commissioner on its board." Komunal: "Senior Manager,
      Product Design and PM oversight, 2024 to 2025"; it takes two lines in the strip on a phone. The decision desk was
      not answered and stays "Independent consultant".
    - *Glass over the doorway.* One more layer in the letters, under the sheen and over the baked picture: a dark tint
      (rgba 26 22 18 at .6, `--dk`) from 65% to 83% of the picture's width, which is the opening and its lit side. It is
      laid on the door behind the letters, so it does not drift with the picture inside them. Letters against what is
      behind them, in the doorway: median 7.4:1 at 1440 (was 4.6), and 3:1 or more for 100% of the letter pixels at
      1440, 99% at 1920, 95% at 820 and 91% at 390 wide (were 92, 91, 92 and 69). On the wall nothing changed (5.5:1).
    - *Tracking.* Kerning is on and the face has it ("To" is 9.6 px and "AV" 12.1 px tighter than unkerned at 96 px).
      The tightness was the tracking: the headline had -0.03em on the bold wide cut, with an outline and a shadow on
      top, and its letters touched. It is 0 now; the headline still takes two lines at 1440 (1,223 of 1,248 px), 1920
      and 820, and four at 390. The other wide headings go from -0.025em to -0.01em (hero and big), -0.02em to -0.008em
      (section heads) and -0.015em to -0.005em (list names).
    - *Widths in between.* Under 1100 wide the role sits under the name in the strip; the phone layout of the bands
      starts at 720 (640 for an hour), so the longer Komunal role never reaches the phone in the picture.
    - *Checked:* the same five tests pass, Chromium only. Not on a real phone, Safari or Firefox.
  - **Headline wordings, and the glass not darkened after all (same day):** the owner: "Decision desk is client work,
    and for advisory role, don't say step back, just say I switched to advisory roles. Check the headline wording again,
    it's still the same, is it on purpose?" and then "On second thought, don't darken the glass text on the door".
    - *Copy.* Decision desk: "Client work as an independent consultant, 2025 to now". Dash and Lumio: "... From 2021 I
      switched to advisory roles, as commissioner on its board."
    - *Glass.* The dark tint over the doorway is taken out again (`--dk` and its layer are gone). The looser tracking
      stays. In the doorway the letters are back at a median of 4.6:1 at 1440, with 3:1 or more for 95% of the letter
      pixels at 1440, 94% at 1920, 86% at 820 and 83% at 390.
    - *Headline.* It was kept on purpose, from the live site, and the question about it was never answered. New board
      "The headline: five wordings" (`gen_headline.py`, `shot_headline.js`), each set in the glass headline at 1440 and
      on a phone: A "Design leadership, measured in outcomes." (now), B "I lead design that moves the numbers." (my
      pick), C "Design strategy, turned into results.", D "I build design teams that deliver results.", E "Lower cost,
      higher conversion." All fit in two lines at 1440. The landing keeps A until the owner picks.
  - **The all-screen badge on the space station page (same day):** the owner: "There's an update on the badge design on
    the space station part". The lab's badge (experiments-lab `main`, pull request 27) is now a screen for its whole
    front, with one light strip, a line of words under it, the key on the side and the finger reader in the key.
    - *The badge on the table.* One picture for each of the lab's eight states, cut from its "what the screen shows"
      page (`grab_parts.js`, `Badge-screens.dc.html`): at rest, you talk, someone talks, a voice waits, the ship asks,
      a notice, alarm, charge it. The page shows the chosen one; "The ship asks" is shown first, because it has the
      light, the print and the arrow at the key. The page still draws the depth itself (no render, seen from straight
      above): bevel, glass, shadows, the cord, the glow of the light on the table, and now the key as a nub on the
      right side, lit where the lab lights it. A dark veil over the strip moves the light for a voice and an alarm,
      in the lab's own steps, and not at all with reduced motion. The old three-part light, the square key on the
      face and the green print over it are gone.
    - *Rows.* The three sheets (front and sides, whose finger, four ways to wear it) are taken again from the lab, and
      one is added: the six screens of a yes to the ship (`Badge-yes.dc.html`).
    - *Credit.* The references line now names Meta's Muse Charm, which the lab's README gives as the source of the
      all-screen badge.
    - *Checked:* `test_room.js` (each of the eight choices shows its own screen, light colour, movement and key, by
      click and by keyboard; no movement with reduced motion), and looked at 1440, 820 and 390 in Chromium. The check
      of the canvas leaves the new pictures out, so they were looked at in the local build only. Not on a real phone,
      Safari or Firefox.
  - **Headline chosen (same day):** the owner said yes to B, so the mock-up landing now reads "I lead design that moves
    the numbers." The live site still says "Design leadership, measured in outcomes." until the rebuild. On a phone
    the two halves run on, so it breaks as "I lead design / that moves / the numbers." and no word stands alone
    (`@container (max-width: 560px)`). The headline board marks B as chosen and A as the live site's.
    *Checked:* two lines at 1440, 1920 and 820, three at 390; the glass, band, hover and parallax tests pass. In the
    doorway 3:1 or more for 97% of the letter pixels at 1440, 93% at 1920, 91% at 820 and 88% at 390. Chromium only.
  - **Sizes:** headline `clamp(44px, 6.667cqw, 128px)`, so 96 px at 1440. Phone: the door fills the window (at most 215% of
    its width), the picture is cut at 63% so the wall is left and the doorway right, and the sentence stays on the wall.
  - **Type:** `HEAD` is Mona Sans wdth 125 weight 400 (names 500, wordmark 600), `SANS` is Mona Sans; sizes are those of
    pair C. The project page (`gen_room.py`) takes the same faces and was put on the canvas again. Boards made before this
    date keep Unbounded and Hanken Grotesk on the canvas; run again they would take the new faces (`gen_pairs.py` asks for
    the plain headline with `hero(glass=False)`).
  - **Checked** in Chromium (`shot_landing.js`, `test_landing.js`, `test_glass_landing.js`, then
    `test_glass_contrast.py land`): no sideways scroll at 1440, 820 and 390; the letters' picture sits at the same position
    as the door's at four windows; contrast of the letters against 3:1 for large type, at rest, measured again with the
    streak: on the wall 5.0 to 5.5 (98% or more of the letter area passes), in the doorway 4.5 to 4.6 with 91 to 92%
    passing at 1440, 1920 and 820, and on a phone only the word "in" stands at the door's edge, where 69% passes. While
    the page scrolls the letters at the door's edge show wall where the door is, by up to 7% of the scroll; not measured. **Not checked:** Safari and Firefox (not installed here), a real
    phone, the light under the pointer, and the live site, which is untouched.
- **Reference board** (`moodboard/gen_walk.py`, page "Project page" on the canvas): the three bars at half size, the corners
  before and now, what changed inside a project page, and thirteen references with credits (`nav_refs.json`). The board of the
  fourth review, with its eight references (`walk_refs.json`), is in the history.
- **Open:** which of the three bars; whether "a single line" means a row each or the sideways line for every part; which other
  elements to cut out of the screens; whether the one main action should stay filled or become inline too; which arrival and which face; the page for
  a shipped product (LinkAja or Komunal), which needs more screens captured and would put results after the facts; fresh sharp
  captures of every screen; then the final scenes.

## Site revamp, round three: three complete routes (2026-12-28, open)

Numbered on from round two. Unlike the earlier rounds, each one is a whole site with all eight case studies designed in it.
Live as the "Revamp, round three" artifact (slug `694acaef-ec86-4dcb-bc33-fa89367a41b7`); sources in `design/mockups/revamp-3/`.

- **7 Sentence:** the portfolio is one sentence that always fills the window. Phrases unfold into more words; solid phrases open
  a case. Familjen Grotesk, two flat colours at a time, taken from the product. GSAP only.
- **8 Size:** "Same job, different distance." Screens stand on one three.js studio floor at true relative size, from the crew badge
  to a billboard, and scrolling walks the camera back. Anybody, whose letters widen as the screens grow.
- **9 Dial:** "How much should the screen decide?" One glass control rebuilds the page in five steps, from a table to one button.
  Orange means something waits for a person, so the middle step, his answer, is all orange. Hanken Grotesk.
- **Copy:** `cases.js` holds the case studies once for all three; only facts from the current site and the resume.
- **Sizes in Size:** only the badge (86 by 55 by 5 mm) and the panel (7.5 inch) are facts. The others are estimates for the scene and
  are never printed. The opening line does not claim to show every screen.
- **Charts:** the Komunal 43 and 55 sit on a track whose full width is 100.
- **Build:** `python3 design/mockups/revamp-3/build.py <outdir> [route ...]`; `shot.cjs` takes screenshots and reports errors.
- **Not measured:** smoothness on real devices. Everything here was seen through a software renderer.

## Site revamp, round two: six directions (2026-12-28, open)

Asked for: start over, carry nothing across from the site or from round one, change the story too, with new ui-catalogue references and GMUNK
references from the web. `design/mockups/revamp-2/` holds six live directions in one page (keys 1 to 6; 4 to 6 were added when more designs were asked for). Preview: "Revamp, round two",
https://claude.ai/artifact/UV6r4c2gbU1tNfFNb2Tzqq. Build with `python3 design/mockups/revamp-2/build.py <outdir>`.

- **Pause** (Onest): a film about pausing films to look at the screens. Scrolling moves one camera past glowing panes; the text is subtitles; Space or the button
  stops the film and shows notes on the screen in view. Recommended.
- **Hundred** (Host Grotesk): each project told as a hundred people. The same 100 blocks rearrange to the true counts (72 and 28, 43 then 55), one flat colour each.
- **Disc** (Unbounded and Onest): one screen, no scroll. Roles are arcs of light placed by their real dates; turning the disc shows which ran together.
- **Ask** (Mona Sans): each project opens with a user's question in window-sized letters, which melt into the answer. The questions are written for the page.
- **Day** (Red Hat Display): one day from sunrise to orbit, told by a glass clock over a shader sky. The last scene shows the real time in Jakarta.
  The people and times are invented scenes, apart from 19:40 and 09:42, which are on the screens.
- **Still** (Geologica): "I take things away." A white relief with traced shadows; two coloured lights add up to white, so colour shows only in shadow.

Facts come from the resume and the site. The restaurant entry never names Dash. The Dash, LinkAja and Komunal panes are simplified drawings, not screenshots.
Full case studies are not written for any direction yet. References, with links, are in `refs.json` and in each direction's Notes. gmunk.com refuses
automated visits, so GMUNK references come from interviews and articles; ideas only, no images or assets.

## Site revamp: six directions (2026-12-28, open)

Asked for: a fresh, minimal, brutalist look led by type and layout, with glass, bold colour and shaders, built with three.js and GSAP.
The content and its order stay as agreed. `design/mockups/revamp/` holds six live directions in one page (keys 1 to 6): Signal (red, Anton, dither),
Lens (white, Geist, liquid glass over the headline), Flute (cobalt, Instrument Sans, reeded glass and sideways panes), Block (poster colours, Inter Tight,
stacked sheets), Burst (dark, Archivo expanded, light streaks) and Plates (pink, Switzer, 3D glass sheets).
Each option lists its ui-catalogue references with credit under "About" (`refs.json`); video references were judged from their poster frames.

- Build: `python3 design/mockups/revamp/build.py <outdir>`. `lib.js` is three.js 0.170 and GSAP 3.13 bundled with esbuild from `lib-entry.js`.
- Artifact: "Revamp options" (https://claude.ai/artifact/VwgUQ6CFp8UcMUpxCENsJE), updated in place.
- Nothing in `index.html` or `assets/` has changed. The Lab entries above are held until a direction is chosen.

## Lab: restaurant OS and space station (2026-12-28)

Two new Lab entries, `lab-os` and `lab-station`, before the e-ink brief and the cockpit. Status: on the hi-fi artifact for
review; `index.html` and `assets/` are rebuilt once the owner approves.

- **Owner's decisions:** the space station screens can be public. The restaurant entry appears without a "personal concept"
  line, and its product name is never written (copy, captions, alt text); only the D mark shows, on the collapsed rail.
  Four full Lab entries are fine.
- **Pattern:** the usual hero and drawer. No key numbers, because neither has a measured result (`case_section` now skips the
  unit when a case has none). The Lab band moves to the first Lab case (`LAB_FIRST`) and is the target of the nav's Lab link
  (`#labs`); `#lab` still opens the e-ink brief, so old links keep working.
- **Drawings:** scenes `restaurant` (guests' phones, kitchen tickets, dashboard) and `station` (modules, readings, crew wall)
  in `stack.js`.
- **Pictures:** `design/images/lab/*.webp`, about 2 MB together, placed by `pic()` and `pics()`. `phone=True` swaps in
  `<name>-m.webp` up to 600px wide, where a whole wide screen can't be read. They are photographs of the prototypes and 3D
  renders in the owner's private experiments repo. The dashboard is captured with `.shell.is-collapsed`.
- **Added after the first preview (owner):** the dashboard's OSINT part, under its on-screen name "Public voice" (the Google,
  Instagram and TikTok marks stay, because they name the source), and the medic's screens.
- **Dates on the screens differ:** the dashboard is 21 and 24 December, the kitchen 11 December. The copy treats them as
  separate moments, not one night.
- **Kitchen screen:** shown once, under the restaurant; the space station entry says its look came from there.
- **Local checks:** give `portfolio-hifi.html` a doctype and a charset first, as the artifact host does. Opened as a bare
  file it is in quirks mode and the line drawings never start.

## Section mockups (2026-10-13)

One section at a time can be polished in isolation:

- `SECTION=<case id> python3 design/tools/build_hifi.py <workdir>` writes
  `<workdir>/section-<id>.html`, containing only that section with its case
  study open.
- The first one is Independent consulting (`SECTION=ai`), published at
  https://claude.ai/artifact/9aoEWd4gAhPedgSMt6ACBE.
- Its enterprise AI "decision desk" now lives in the repo as
  `design/sections/ai-decision-desk.html`, the editable source that
  `build_hifi.py` reads instead of the live-site capture. Chrona still comes
  from the capture.

## Open decisions

- **Cockpit fan placement**: top of the drawer (wireframe v2) or back in the
  hero beside or instead of the stack.

- **Case order**: by impact (LinkAja first; recommended) or by date (newest
  first). The wireframe toolbar switches between them.
- **Default state**: all cases collapsed (current wireframe) or LinkAja open.

## On hold: why, and what unblocks it

The Garmin cockpit's 3D fan (a tilted `preserve-3d` stack of glass screens that
turns and swipes each screen away) is scroll-scrubbed today. That is why it
pins the page for about 3.7 screens (`.gx-track.is-anim` is 100vh + 2.7×100vh).

Agreed direction for Garmin (**option 2**): keep the fan in the hero at a
fixed height of about one screen, driven by a timer and clicks instead of
scroll position. Same 3D look and same screens. In the wireframe (v8) it
advances every 4.5s, pauses on hover or focus, steps with ticks, arrow keys
or a swipe, plays only while on screen, and opens the drawer when the front
screen is clicked.

The owner then asked to apply the fan to **every** section hero instead of
hiding visuals in drawers. Plan for that:

- Each hero gets a fan of 3–5 cards built from that section's visuals.
  Background gets no fan.
- Every card uses one glass frame at about 16:10 so mixed charts, phones and
  laptops stack cleanly.
- It auto-advances every 4–5s; pauses on hover or focus; supports click, arrow
  keys and swipe; shows a caption and ticks; reduced motion means static with
  manual stepping.
- The front card turns nearly flat to stay legible. Only the front card runs
  its live animation.
- Clicking the front card opens the drawer and scrolls to that visual at full
  size. The fan is a preview; the drawer stays the readable version.
- To avoid repetition, the fans zig-zag (alternate tilt and side) and only the
  section in view animates.
- For performance, off-screen fans pause and fans build lazily near the
  viewport.

**Why it's on hold:** to look right next to the cockpit, the other works'
visuals need to reach the same polish first. The owner wants to iterate on
those before continuing. Resume from here.

## Technical notes for whoever picks this up

- **Rebuilding the site.**
  0. Once: `cd design/stageshow && npm install --ignore-scripts` (the Stageshow demos are bundled with Vite). After changing a
     demo's finished frame, `python3 design/stageshow/build_posters.py`.
  1. Serve the repo: `python3 -m http.server 8765`.
  2. Grab the live sections from `design/source/legacy-index.html`. For a
     fresh work directory, unpack the bundle there first (`unpack.py`), since
     `build_site.py` takes GSAP from `<workdir>/unpacked/assets/`. Then run:
     - `grab-sections.js`
     - `grab-clients-cockpit.js`
     - `grab-site.js <workdir>`
  3. `python3 design/tools/build_hifi.py <workdir>` assembles the page; it
     writes `<workdir>/portfolio-hifi.html`, the hi-fi artifact.
  4. `python3 design/tools/build_site.py <workdir> .` writes `index.html` and
     `assets/` (including `assets/stageshow/`, built from `design/stageshow`).

  `build_hifi.py` reads `stack.js` and `hifi_shell.html` from the repo; only
  the captures come from the work directory. Copy or edit content in the
  captures or in `build_hifi.py`, never in `index.html`, which is generated.
- `design/source/legacy-index.html` (the old site) is a bundler export: a JSON `__bundler/template` plus a
  `__bundler/manifest` of gzip+base64 assets keyed by UUID, unpacked at runtime
  by a dc-runtime (React). Motion uses GSAP 3.15 + ScrollTrigger (bundled) and
  `motion.js` (`data-m="count|reveal|stagger|ba|bar|scrub|parallax|draw"`).
- `design/tools/unpack.py <index.html> <outdir>` extracts `template.html` and
  every asset.
- To capture rendered sections with images inlined: serve the repo
  (`python3 -m http.server 8765`), then run
  `node design/tools/grab-sections.js <outdir>`. It runs with reduced motion so
  no GSAP from-states leak into the markup. It picks sections by child index of
  `[data-r="page"]`; update the indices if sections move.
- `design/tools/build_hifi.py <workdir>` builds the hi-fi mockup from those
  captures, using `hifi_shell.html`. It expects `<workdir>/hifi/*.html` and
  `<workdir>/unpacked/assets/`.
- `design/tools/measure-sections.js` prints per-section heights in screens.
- Gotchas found while building the mockups:
  - `position: sticky` (the cockpit stage) breaks inside an `overflow: hidden`
    drawer. Unclip the drawer once its open transition ends.
  - Call `ScrollTrigger.refresh()` after a drawer opens. For reveals inside a
    drawer, prefer IntersectionObserver, because ScrollTrigger's cached
    positions go stale while the drawer height animates.
  - The chart bars already use a CSS scroll-driven animation
    (`animation-timeline: view()`). Don't pause or override them.
  - The site CSS targets `[data-r~="stat-row"] > div`, so new index cells that
    are `<a>` need their own container-query rules.

### Chrona has its own page (new site)
Chrona moved off the Decision desk page to `pages/chrona.py`, and up from "More work" to a band of the landing. Screens come from the product's own
(private) repository: the store screens and the single pieces of the landing page, copied into `worlds/screens/chrona-*.png` and `next/shots/chrona/`. Words come from its
public landing page; strategy, research and team notes stay out. The 60% and 40% figures are targets and say so. The render is one phone on a block in late sun:
a version with three phones on steps was dropped in review ("looks weird compared to the existing other apps"), so every app keeps one screen and one simple place to stand.
Role is "Co-founder" everywhere (owner, 2026-12-30). One circle in the mockup carries a partner's name, so the site's screens say "Studio"; they were shot from the mockup with that word swapped at capture.

## Genki Sushi shows all four modules (new site)

The Genki part of About takes the full width with three pictures, all drawn by `tools/genki.py`: the queue display and queue manager, the kiosk with its ticket, and
the guest's phone. Denny asked for a new reading of the UI (as with MATA2), not a copy of the 2016 screens with their old status bar. What each module does is kept
from the original design file, which stays in Denny's Drive; the numbers and times agree across all the screens.

### Calendars of Genki Sushi and MATA2

Both had the same row of four day boxes. Each now has a calendar made from its own world: Genki's month is a sushi belt (a plate is a day with tables left) with
busy hours as bars; MATA2 picks the day on a strip of film and lays the showings on the evening, each as long as the film. References from ui-catalogue, looked at
for the idea of building a calendar from an object and for showing a state on each day: Minimalist Machined Metal Perpetual Calendar by Ras Maus
(https://x.com/RasmusNielsen/status/2025671278196138151), Interactive Date Picker Stamp by Solutionb (https://x.com/SolutionB2u/status/2099695046178083303),
Interactive Monthly Moments Calendar by Aleks (https://x.com/aleksliving/status/2094603807615258784), Strain App Calendar by Dominik Tyka
(https://x.com/tyka_dominik/status/2125900361022230637), and the table booking screen of Swiggy.

Denny then chose a second option for MATA2, and it is the one on the site: the countdown circle at the start of a reel, read as a clock face from noon to
midnight, one ring per cinema and one arc per showing. The film strip can still be drawn with `tools/mata2.py FONT_DIR strip`.

The circle was then drawn in full (owner: polished, with detailed illustrations): the sky turns with the hours, the moon of the film's poster is the middle, the
night train on its track is the time now, and each cinema has a small front. Looked at in open-ui: Apple Watch Solar Dial (1626494941), Moonlitt (1960639940),
Sunlitt (1739347842). Nothing was copied.

### Summarecon Malls redrawn

`tools/summarecon.py` draws a new reading of the rewards app: a home screen with a membership card (owner: a card, not points on a receipt), the camera on a shop
receipt, and the receipts sent as a timeline. The drawn mall front, bakery and table of the first version are gone, photos took their place; the shops and the member are made up; the logo is the
site's copy. Looked at in ui-catalogue: Klarna, Grab, sweetgreen, Swiggy, Instacart and PayPal screens (each belongs to its company). In open-ui: Study Snacks shop
(1955065080), Swiggy gourmet header (1008909684), Apple App Clips scan (1505364367).

### Each redrawn app has its own shapes

Owner (2026-12-30): the buttons, corners and elements of the redrawn apps were too much alike; Genki Sushi stays as it is.

- *MATA2* keeps the buttons of the real app (owner): a slim sand pill with a small label in capitals, and small square time chips in sand and grey. The cast is
  initials in circles (owner; drawn portraits were tried and dropped). The paid ticket carries the Night Train poster.
- *Summarecon Malls* has corners of 12, a tab bar fixed to the edge with a raised square camera button, and a slide to send in place of a button. The slide
  is a common payment pattern; its open-ui entries are CRED (1955483596) and Swiggy (1871810625).
- *Foodhall* has corners of 4, square add buttons and a dark green bar that fills the bottom of the screen.

Owner, same day: Foodhall "looks bad", use real photos, polish everything; Summarecon should look "like a real shipped app". Both were redrawn from the start after
looking at shipped apps in ui-catalogue (Instacart, Uber Eats, DoorDash, Swiggy, sweetgreen for the shop; 7-Eleven, Klarna, PayPal, Nike, Cash App, Gojek for the
rewards; each screen belongs to its company). What was taken from them: screens drawn at true phone size and then scaled, white ground with one brand colour,
products cut out onto one quiet ground, real photos, five plain tabs. The photos are from Unsplash under its free licence; their addresses are in the two scripts.

## The new site is live (2026-12-30)

Owner: "Let's ship it". `design/next/tools/golive.py` copies `design/next/site/` to the root of the repo: ten pages, `img/`, `js/`, `stageshow/`. The old
`index.html` and `assets/` are removed; they are in git history (commit `0ab4804`) and their sources stay in `design/`.

- Logos and the portrait the new build takes from the old site moved to `design/next/shots/from-old-site/`.
- Easter eggs: owner, "must go sadly, I'll build it another day". They were in the old page only: ten taps on the profile card (`build_hifi.py`), the
  terminal with the rabbit (`design/sections/egg-matrix.html`), the crab at the footer (`build_hifi.py`). The sources are kept to build from.
- Old section links that are pages now go to them: `#ai`, `#board`, `#background`, `#lab-ui` (`OLD_LINKS` in `build.py`).
- Shared links show `img/share.jpg`, 1200 by 630, taken from the landing by `tools/share.js`.

## Acme Deposit in the Lab (2026-12-30)

Called Acme Deposit since 2026-12-31, by request, and the page is `acme-deposit.html`. The repository it comes from is still `acme-deposito`, and "Bilyet Deposito" on the certificate is the real Indonesian name.
Beside its name, every band of the Lab cascade says in a few words what it is, then the year ("2026 is repeating and bears no additional context"), in the same form as the work bands' role and years.
The words have to make sense on a closed band and must not repeat the sentence under them.
The Lab dates from 2026 only (the owner started with Claude Code that year), so its page says 2026. Under 360px the landing's mail button is a circle, because the name and the words did not fit side by side.

Built from the brief in pull request 39 (`design/lab-acme-deposito.md` on its own branch), in the new site's system. Page: `design/next/pages/acme_deposit.py`.

- **Where it shows:** a page of its own (`acme-deposit.html`), a card on the Lab page, the third band of the landing's Lab cascade, the footer, and
  the round of doors (after Space station, before Lab). The Lab now counts six builds; its cards are two rows of three.
- **Story:** the layout follows the width of the window, never the device. Four parts: on a phone, the rounds of options with the chosen one lit, six ways
  to hold a folding phone, and working with Claude Code (dated decisions and the rules it works under).
- **Six ways to hold it** is one drawn device that changes shape, with radio buttons and no script. A ruler under it shows the width left beside the bars
  (382, 594, 669 or 867 points) against the line at 713. Laptop is the exception to the rule and the page says so.
- **Pictures:** screens only, never sources or documents. The phone screens and option tiles are captures of the mockups in `acme-deposito`; the status bar
  above the phone screens is drawn here. The folding phone's screens come from the finished boards (`design/duo-carousel/screens`). Those carry slivers of
  a device frame and a camera in their corners, so `python3 next/tools/acme.py <acme-deposito folder>` masks them out first. Run it before using a new one.
- **Not used:** the 3D renders made with Apple's iPhone Duo model, Apple's frames and guideline pictures, and the cover with hands. The render on this page is
  a plain folding phone modelled in `worlds.py` (`book()`, shots `room-acmeside` and `band-acme`): two leaves, a hinge, no logo and no camera.
- **Claims:** it is called a concept. No design time is given, because the git history does not show it. "31 tests" is the number that `npm test` ran in that
  repository on 2026-12-30. The certificate is cut above its bracketed placeholders.
- **References (ui-catalogue):** the row of device positions under a folding phone by Davyd NRB (x.com/tell_me_mur/status/2101388475513631145), and a panel whose
  layout follows its width by Alvish (x.com/alvishbaldha/status/2105538797970809133).

The certificate on this page is live, not a picture (2026-12-31, Denny's request: "animated just like the one on the mockup"). It loops, which is an exception to
"one entrance, not continuous". `bilyet()` in `pages/acme_deposit.py` rebuilds the card from the mockup's `A2-detail.html`: tilt, foil strip and sheen share one 6 second loop.
Foil and sheen move by transform, not background position, with the same start and end. It has no enlarge button, and holds still when the visitor asks for less motion.
The text is set in Geist and Geist Mono (SIL Open Font License), cut down to the characters on the card; they are part of the card, not of the site's type.

Three rounds of options, not four (2026-12-31, Denny): the round about the lens itself is gone, and the chosen timeline shows what those two rounds led to, the lens on the
left with the notched frame and "Today" before it, as in `A1-portfolio.html`. The outline of a chosen option takes its corner from the card in the picture (`r` in `rounds()`).

The deposit card and the maturity card are explained part by part instead of as rounds of options (2026-12-31, Denny: "just use the chosen cards ... explain about the anatomy or
function just like we did in space station lab"). `anatomy()` in `pages/acme_deposit.py`: the card lies flat in the middle, a line runs from each part to its words, a press or hover
lights that part, and the buttons under the card change its state. Under 1240px the words go below the card. The pictures are the current phone screens (`A1-portfolio.html`,
`A2-detail.html`, `A2-detail-expanded.html`, `A2b-detail-matures-soon.html`), not the option sheets. The timeline keeps its three options. The part is called "The cards, part by part".

The words on this page were rewritten for a first-time reader (2026-12-31, Denny: "without underlying context about the app, this is pretty much gibberish for first time readers"). The order is
now: what a time deposit is, what the concept tells you, what was tried, then the detail. The 713 point rule only appears in the folding part, and the text of a card or a round stands above it.
The skill `first-read-audit` (`.claude/skills/first-read-audit/`) checks the other pages the same way. It only reports.

## First-read audit: LinkAja and Komunal (2026-12-31)

Each page was read by a fresh reader with the `first-read-audit` skill, then rewritten from the owner's answers. Facts that came from the owner that day:

- **LinkAja:** a team of 6 product designers. The chatbot alone solves the 72%. What became self-service was identity checks (KYC), changing a phone number and moving to a new phone. The old home screen had faint gradients, thin type, and icons in several colours that took a lot of work for each new service.
- **Komunal:** managed a product manager and a product owner. How many people left at funding before the revamp stays private. Compliance was about personal data, data governance and customer agreements.
- **Looked up:** rural banks usually pay more interest than commercial banks, and Komunal holds ISO 27001 (depositobpr.id, its own statement). The owner confirmed that standard, the move to a new phone, and Easycash as loans.
- **Order:** support goes before and after, then the split, then the cost. Both openings name the problem before the results.
- **Mistakes fixed:** the Komunal example said 6.25% where the app says 6.75%; the design system picture showed three identical cards, and now shows the three old ones above them (values from `design/sections/komunal-design-system.html`); two sprint labels overlapped on a phone.
- **Words:** "transfer method", never "rail"; "sorted by what people need", never "intent routing"; Indonesian only inside product screens.
- The Komunal demo's two step lines changed, so its bundle and wide poster were rebuilt.

## Designer and builder (2026-12-31)

The owner asked to bring "a designer and builder at heart" into the About page, because AI took them from Figma to a GitHub repo.

- **Landing headline kept:** "I lead design that moves the numbers." The roles they want are about leading people and results, so that comes first. "Builder" is in the line under it, and the About section ends with building their own ideas.
- **About headline:** "A designer and builder at heart." The old one repeated the timeline; the years and companies are still in "In short".
- **Not a Claude Code story (same day):** the owner: "don't lean too much into Claude Code narrative". The introduction leads with leadership and outcomes, then two sentences on building, and names AI but no tool. The tool stays where it is a plain fact: the Lab, the certificates and the list of tools.
- **Facts from the owner:** for most of those years others built the work, and ideas are tested before a team is asked to build.

### The tools in 3D (2026-12-31)

The owner wanted Git and GitHub to show beside Figma and the Adobe suite. Tried first: a stitched tool belt with glass patches. The owner: "don't put them inside a square, just make a 3D version", spinning "like my profile card gold coin", "like items in mario kart".

- **Now (`next/tools3d.py`):** each logo is a solid piece that floats, bobs and spins over a soft pool of light. All seven are the same clear glass: Git and GitHub were ivory at first, to mark them as the newest, and the owner saw a mismatch. What marks them now, by the owner's idea, is a small "New" badge and a hop once after each spin. Empty `NEW` in the file when they are not new any more. It replaces the Tools list under Capabilities.
- **The spin** has the time of the gold seals (one turn in 1.9 s, then a rest, 5.6 s in all), so the logos face the reader most of the time. This loops by request, like the seals.
- **How:** one WebGL 2 shader, no library. It runs only in view; reduced motion gets a still picture; without WebGL 2 the logos are flat SVG. Class names start with `t3d` (`tl` belongs to the timeline).
- **No certificate look:** gold stays with the Anthropic certificates.
- **Not used:** a graph of the merged pull requests, and one large badge.
- **Logos:** Simple Icons (CC0), one colour. The branching lines of neon.tech (in ui-catalogue) were looked at for the graph.

### The years chart, compact (2026-12-31)

The owner, from a phone: "we can make the timeline section more compact". It was 1,543 px tall at 390 and 1,095 at 1440.

- **One tight row for each role:** name, role and bar. The descriptions went, because each project page says it; "at a software house" and "at an e-wallet" keep the context for a first reader.
- **Narrow screens:** the years stand beside the name ("2016 to 2024") and the bar is a thin line. Months stay on wide screens and for screen readers.
- **Names as on the landing:** Appsindo and Komunal. The whole row opens the project.
- The chart on the Dash and Lumio page has the same rows and keeps its descriptions.

- **Then without the bars (same day):** the owner: "make it more compact, maybe ditch the graph all together". On the About page the roles are plain rows now: name, role, dates (`roles()` in `pages/about.py`). The bars stay on the landing and on the Dash and Lumio page.
- **The 3D tools moved up,** to right after the introduction, which ends "from Figma to a working GitHub repo". They stand on the page itself, without a card or a heading.
- **Git left out (same day, owner):** six tools now, one row on wide screens and two rows of three on narrow ones. The "New" badge and the hop are on Claude Code and GitHub.
- **Dates under the role on phones (same day, owner):** name, role, then dates, all on one left edge so the eye runs straight down. Wide screens keep the columns. The underline is for a mouse only; on a phone it stayed on after a tap.
- **Dash and Lumio named once (same day, chosen by the owner from three layouts):** the board role sits under the founder role without a line between them. Each still has its own link.

## Resume (2026-12-31)

The owner asked for a new resume PDF and a fresh design from ui-catalogue. `python3 design/resume/build.py` writes `denny-ryanto-resume.pdf`
at the root; the words are at the top of that file and must match the site.

- **Look:** the site on paper. The name runs the full width like a wordmark, then thin lines, dates in a left column and a light, larger profile. Black on white, Mona Sans, no accent colour, no numbered sections.
- **References:** ODA (oda.services), Fons Mans (minimal invoice), Kasper (A4 invoice template), Unknown Untitled. Ideas only, nothing copied.
- **For hiring systems:** real text in reading order, tagged, static cuts of the typeface. Two A4 pages, and LinkAja starts the second.
- **New facts, from the site unless noted:** 6 designers at LinkAja, 2 designers (from the owner, also on the Komunal page now), a PM and a PO at Komunal, 43% to 55%, 72% by the chatbot, ISO 27001, Dash and Lumio numbers, Chrona, GitHub.
- **Chosen from five designs (owner):** the wide name. Off-grid, super letters in blue and orange, and a standing name were drawn and not used. All black, with the space in the name: two shades of black, and the name in one piece, were tried and dropped. Without the space, hiring systems read "DennyRyanto".

## Site icon (2026-12-31)

D and R as two solid boxes (owner's pick and idea: make the bounding box part of the design). In a browser tab there is no square behind them: black, and cream when the browser is dark. The PNG and the phone icon have cream letters on black. It replaces the three slabs with the lime top, which belonged to the old site. `python3 design/next/tools/favicon.py` draws all three. The files have new names (`icon*`) because browsers keep an old icon for a long time.

Not used: a plain wide D ("looks like a normal alphabet"), a D cut like the corner of the room ("looks like a Peace symbol"), the D of the Dash logo, a D box with a pointer, a quarter circle or a slice, and a pixel D.

**The mark in the header (owner's idea).** The first piece of the bar on every page is the DR mark in a round glass button. Under a mouse, with the keyboard or with a tap, the button widens and "Denny Ryanto" comes out beside the mark. The mark itself never changes. When a visitor arrives on the landing, the name shows once by itself for about three seconds, so nobody has to find it. On the landing the button leads to the top; on every other page it leads to the landing, and there on a touch screen the first tap shows the name and the second follows the link. "All work" still returns to the list. On narrow windows All work and Get in touch fold to their signs while the name is out. Code: `mark()` in `gen_landing.py` and the block before "the way back" in `kit.py`; the shapes are the same as in `favicon.py`.

Not used: the two boxes as the first letters of the name ("that's weird, keep the wordmark and my name separate"), and the R tucked behind the D with a curved gap ("I like the previous DR mark").

**The years start up (owner's idea: "a startup animation").** Once, when about a third of the timeline on the landing is on the screen, the rules draw across and a reading head runs from 2011 to now. On a phone it goes down the ruler with the year counting beside it, the marks swell and glow as it passes, and each job switches on when it gets there. On a wide window a line sweeps the years from left to right and every bar grows with it, so jobs that overlapped grow together. About two and a half seconds, then the section is exactly as it was. With reduced motion everything is there from the start, and moving into the list with the keyboard finishes it at once. The swelling marks come from a slider by withAnimation in ui-catalogue (https://x.com/withAnimationUI/status/2118682546951360730). Code: the block "the years start up once" in the script and the styles of `kit.py`. Arrows only move under a mouse now: on a phone one stayed nudged after a tap.

**The AI tag in the lab (owner's idea).** A small outlined tag with a spark after the name, with the same round ends, height and type size as the "New" badge on the tools, on the landing and on the lab page. It marks builds with AI inside the product, not builds made with AI, because all of them are. Restaurant OS has it (the AI proposes, a person decides) and so does Space station (the ship suggests, and takes spoken orders). Cockpit does not: its notes put AI out of scope. The daily brief, the shoe tracker and Acme Deposit have none. The list is `WITH_AI` in `kit.py`.

**Folding without live blurs.** The owner saw the lab stack glitch on a phone each time the shoe tracker folded. The pictures were blurred live as they folded, and at that point five ran at once; the scroll fell to about half speed. Now each band has a small copy of its picture that is already blurred and darker (`soften()` in `build.py`, inside the page itself) and it fades in instead. The folded strips look the same. Do not animate `filter` on the bands again.
The owner still saw glitches at the cockpit, the sixth picture. On a phone each band loaded a whole 3200 by 2000 picture and showed a slice: about 125 MB in memory for the lab stack. `soften()` now cuts a `tall-*.jpg` for phones, about 40 MB for the six, and the arrows of the stack have no live glass on a phone. If a band's picture gets another height in the styles, change `TALL` in `build.py` too. To test a scroll, send real touch events and check that the page moved: a simulated swipe once reported a smooth scroll on a page that stood still.
The owner's recording then showed the fault itself: as the cockpit docked, three strips lost their words for a few frames, because the words were a layer of their own above a soft picture that faded in. On a phone a band is now one drawing with no fade in it, and the wall behind the name is soft in the picture file. The soft copy that fades in is only for the wide layout. The same recording showed the blue tap colour of Android over the whole band; it is off, the arrow already answers a touch.
A look over all eleven pages for the same faults: no other page puts words over a picture that fades with the scroll. The picture of the next project at the foot of a project page blurred live; on a phone it now only settles from 1.09 to 1. The tap colour is a light tint for the whole site, set on `html`; large picture links show none and answer with their arrow or picture. The fold background and the 3D tools draw all the time by choice, and stop when out of view.

**The profile card is a clear lens (`next/cardlens.py`).** The owner found the card off beside the rest: a flat grey plate with a streak that slid in tilted. Three live options were made (the bar's frosted glass, a clear lens, a pill and a plate that part like drops) and the owner chose the clear lens. The bar itself only blurs, its drop adds a lit rim; the card has real refraction: its shader works out the folds behind it again at a bent place, so it works in every browser. The colour split at the edge is kept small, there is no accent colour on this site. It fades in once where it stands. The lanyard, the slot, the streak and the slide from the side are gone. If the folds' formula changes in `folds.py`, change `folds()` in `cardlens.py` too. References: Kevser, Shader Development Studio, Three.js, Florian (all in ui-catalogue).

**The facts plate on project pages keeps its original glass.** The clear lens was tried there too, bending the rendered scene behind it, and the owner turned it down: with a lit rim it was distracting, without one it looked beveled. The lens is for the profile card and the foot of the page.

**The foot of every page is a clear lens too.** The owner asked for it there after turning it down on the facts plate. The moving folds sit behind it in place of the warm glow; the same `cardlens.py` draws both, darker in the middle here because there is more to read. `build.py` puts the folds and the lens on every page once.

**The AI tag has a light running around it (owner's idea).** People know AI by a glow or a shimmer. Three effects in two colour sets were tried live (rim light, shimmer, aura; warm and cool, full colour) and the owner chose the rim light in full colour: orange, pink and violet. It is the only bright colour in the site's own parts, and only on this tag. CSS only, in `kit.py`; the second tag runs behind the first so they never move in step. With motion turned off the light stands still. References, all in ui-catalogue: Mark Lou, ty, Jakub Krehel, Kevin Grajeda.

**Acme Deposit: the two cards stay whole, with a few short labels (2026-12-31).** Four tries, all by Denny on a phone. A list of parts to pick: the result was out of sight above. A row to swipe: "it's just a UI anatomy, not necessary to have user to do selection". The card cut into pieces with a sentence under each: "looks chopped up and there's too much to digest here since the UI itself is full of text". Now it works like the wrist computer on the space station page: the card in one piece, three labels of a few words on thin lines, one sentence above. The labels only name what the card does not already say about itself. The lines draw once. The timeline is two plain pictures, all 12 deposits and only January. Rule: a screen full of text gets few words around it, and nothing looks selectable unless choosing it shows the reader something they came for.

**The lines over a picture are hidden until asked for (2026-12-31).** Denny: "if the lines are too distracting ... maybe a hide toggle? It's both on space station and acme deposit". The two deposit cards and the wrist computer start clean. The badge had one note and lost it, with its button: "a button for a line is too much". A small "Notes" button by each picture shows all its lines and labels at once, and hides them again. The sentence beside the picture carries the main point, so nobody has to press it. It is plain grey words with an icon and no outline or fill, because as a pill it "competes with the other buttons on mobile". The button sits where the picture and the button are in view together. `notes()` and `NOTES_CSS` in `gen_room.py`, the press in `kit.py`. It is a real button and not a checkbox, because the wrist shows its first screen while nothing in it is checked. References, both in ui-catalogue: Muhammad Dani Asyrofi (one switch for all annotations), Aina (dots on a drawing, not used: it brings back picking parts one by one).

## First-read audit: Acme Deposit (2026-12-31)

Read by a fresh reader with the `first-read-audit` skill, then fixed from the owner's answers. It was understood on the first phone screen; the fixes are lines that seemed to disagree with the pictures.
Facts from the owner that day: the mockup is a showcase and visitors can't open it, so the page says it "isn't public"; the grouped list was dropped only because this is a showcase, so that line is gone; Claude Code got the
layout of iPhone Duo's navigation bar wrong at first, because the phone and its guide are newer than its training. The project's handoff (section 12, points 6 and 7) dates the redo from Apple's guide to 24 October.
The colour key moved from the phone part to the cards it explains. The month frame's position is no longer in the log: it was the smallest call.

## An entrance waits until it can be seen (2026-12-31)

The owner, on the profile card on a phone: "there's a long paragraph before the card. The user opening my website for the first time would miss the start-up animation. Scan the website for more of this pattern."
The scan found it everywhere: every diagram on the project pages started with 1 to 8% of itself in clear view on a phone, because it started at 12% and the menu at the foot covered most of that.

- **One rule, `whenSeen()` in `kit.py` (`SEEN`).** The clear part of the window is what the bar and the phone's menu leave free. A drawing starts when 60% of it, or 60% of the clear part, stands there. At the end of a page whatever is in view starts.
- **The profile card and the plate at the foot** wait for 85%, or 60% of the clear part. Until then they lie there as unlit glass, so the place is not empty.
- **A list taller than the window** starts at 40%, and each part below waits (`.wait`) until it is in clear view itself.
- **The years on a phone** start at 42% of the clear part, because they draw from the top down and leave the space black until then.
- **Plain cards that only fade in** keep the early start: late, they would leave holes.

## The Lab is made with AI tools, not one of them (2027-01-01)

The owner: "the wording leans heavily to Claude Code, there are works that I've done using other AI platforms". Lines that speak for the whole Lab or for all the AI work now say "AI tools":
the Lab's line on the landing, the Lab page's title, description and facts, the Lab's door on other pages, and "Concept to software" on the AI page.
A line about one project still names the tool that project was made with. The owner: "It's a combination with Claude", with images for the bedside e-ink panel and the shoe tracker made in ChatGPT and Gemini, so both say so and the Lab's facts name all three. The Garmin cockpit was made entirely with Claude. The three certificates keep their names.
