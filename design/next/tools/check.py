"""Reads every built page in design/next/site/ and lists what a visitor would trip over: links and pictures that lead nowhere,
anchors that do not exist, pictures without a description, ids used twice, a page without one h1, and words the site does not use.

    python3 design/next/tools/check.py
"""
import os, re, sys
from html.parser import HTMLParser

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
WORDS = ["—", "!", "Dash AI", "personal concept", "step back", "stepped back", "gallery", "emulator"]     # checked in the words a visitor reads
ALLOW = {"lab.html": ["personal concept"]}     # the Garmin concept says so on purpose


class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids, self.links, self.imgs, self.h, self.text, self.skip, self.title = [], [], [], [], [], 0, ""
        self.in_title = False

    def handle_starttag(self, tag, a):
        a = dict(a)
        if "id" in a: self.ids.append(a["id"])
        if tag == "a" and "href" in a: self.links.append(a["href"])
        if tag == "link" and "icon" in a.get("rel", ""): self.links.append(a["href"])
        if tag == "img": self.imgs.append((a.get("src", ""), a.get("alt")))
        if tag in ("h1", "h2", "h3"): self.h.append(tag)
        if tag in ("script", "style"): self.skip += 1
        if tag == "title": self.in_title = True

    def handle_endtag(self, tag):
        if tag in ("script", "style"): self.skip -= 1
        if tag == "title": self.in_title = False

    def handle_data(self, d):
        if self.in_title: self.title += d
        elif not self.skip: self.text.append(d)


pages = {}
for f in sorted(os.listdir(SITE)):
    if f.endswith(".html"):
        p = Page(); p.feed(open(os.path.join(SITE, f)).read()); pages[f] = p
bad = 0
for f, p in pages.items():
    out = []
    for i in sorted({x for x in p.ids if p.ids.count(x) > 1}): out.append(f"id used twice: {i}")
    if p.h.count("h1") != 1: out.append(f"{p.h.count('h1')} h1")
    for href in p.links:
        if href.startswith(("http", "mailto:")): continue
        page, _, frag = href.partition("#")
        t = pages.get(page or f)
        if t is None:
            if not os.path.exists(os.path.join(SITE, page)): out.append(f"link to a page that is not there: {href}")
        elif frag and frag not in t.ids: out.append(f"link to an anchor that is not there: {href}")
    for src, alt in p.imgs:
        if not src.startswith("data:") and not os.path.exists(os.path.join(SITE, src)): out.append(f"picture not there: {src}")
        if alt is None: out.append(f"picture without alt: {src}")
    words = " ".join(p.text) + " " + " ".join(a or "" for _, a in p.imgs)
    for w in WORDS:
        if w.lower() in words.lower() and w not in ALLOW.get(f, []):
            k = words.lower().index(w.lower()); out.append(f"word not used on this site: {w!r} in ...{' '.join(words[max(0, k - 40):k + 40].split())}...")
    if re.search(r"\bDash\b", words.replace("Dash and Lumio", "")) and f == "restaurant-os.html": out.append("Restaurant OS names Dash")     # the company by its full name, in the links of the foot, is fine
    print(f"{f:22} {len(p.links):3} links, {len(p.imgs):3} pictures, title: {p.title.strip()}")
    for o in out: print("   !", o)
    bad += len(out)
print("nothing found" if not bad else f"{bad} to look at")
sys.exit(1 if bad else 0)
