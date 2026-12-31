# The DR mark

For LinkedIn posts, decks and documents.

| File | Use it for |
|---|---|
| `dr-cream` | the mark alone, on dark pictures |
| `dr-black` | the mark alone, on light pictures |
| `dr-name-cream` | the mark with the name, on dark pictures |
| `dr-name-black` | the mark with the name, on light pictures |

Each one comes as PNG for posts and as SVG for Figma and print. The ground is clear, and the name is drawn as shapes, so no font is needed.

- In a LinkedIn picture, put it once, small, in a corner. The mark alone is enough when the post already shows the name above it.
- Leave at least the width of the D free on every side.
- Cream (`#F1EADF`) or black (`#0E0E0D`) only. Don't tilt, stretch or outline it, and don't put it in a box.
- Don't use the D and the R as the first letters of the name. The mark and the name stay next to each other.

`python3 build.py` writes the files again. It needs `fonttools`, `brotli`, `uharfbuzz` and Playwright.
