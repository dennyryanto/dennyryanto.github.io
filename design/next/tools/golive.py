"""Copies the built site from site/ to the root of the repo, which is what GitHub Pages serves. Run after build.py; it goes live when the change is merged to main.
It replaces the root pages and the root folders img/, js/ and stageshow/, and touches nothing else (the resume stays where it is).

    python3 tools/golive.py"""
import pathlib, shutil
site = pathlib.Path(__file__).resolve().parent.parent / "site"; root = site.parent.parent.parent
for old in root.glob("*.html"): old.unlink()
for d in ("img", "js", "stageshow"): shutil.rmtree(root / d, ignore_errors=True)
shutil.copytree(site, root, dirs_exist_ok=True)
print("copied", sum(f.is_file() for f in site.rglob("*")), "files to", root)
