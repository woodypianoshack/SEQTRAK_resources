#!/usr/bin/env python3
"""Build seqtrak-sound-list.html from src/seqtrak-sound-list.template.html + data/sounds.json.

The page is static HTML (no JS rendering): this script writes the <main> tables in
place of the __SOUNDS__ placeholder. Stdlib only.

Usage: python3 scripts/build_html.py [--check]
  --check  exit 1 if the page on disk differs from a fresh build (writes nothing)
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / "src" / "seqtrak-sound-list.template.html"
DATA = ROOT / "data" / "sounds.json"
OUT = ROOT / "seqtrak-sound-list.html"


def esc(t):
    return html.escape(t, quote=True)


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def render(data):
    out = []
    for e in data["engines"]:
        k = e["key"]
        rows = [r for r in data["sounds"] if r[0] == k]
        cats = list(dict.fromkeys(r[1] for r in rows))
        chips = "".join(f'<a href="#{k}-{slug(c)}">{esc(c)}</a>' for c in cats)
        out.append(f'<section class="engine eng-{k}" id="{k}"><header class="eng-head"><h2>{esc(e["title"])}</h2>'
                   f'<p>{e["sub"]}</p><nav class="chips">{chips}</nav></header><div class="grid">')
        for n, c in enumerate(cats, 1):  # category order = Drum key order for category jump
            cr = [r for r in rows if r[1] == c]
            key = f'<em title="Category jump: hold Sound Design knob 1 and press Drum key {n}"> · key {n}</em>'
            body = "".join(f"<tr><td>{r[2]}</td><td>{esc(r[3])}</td></tr>" for r in cr)
            out.append(f'<div class="cat" id="{k}-{slug(c)}"><h3>{esc(c)} <span>{len(cr)}{key}</span></h3>'
                       f'<table><thead><tr><th>No.</th><th>Name</th></tr></thead><tbody>{body}</tbody></table></div>')
        out.append("</div></section>")
    return "".join(out)


def build():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    return TPL.read_text(encoding="utf-8").replace("__SOUNDS__", render(data))


if __name__ == "__main__":
    page = build()
    if "--check" in sys.argv:
        same = OUT.exists() and OUT.read_text(encoding="utf-8") == page
        print("up to date" if same else "OUT OF DATE")
        sys.exit(0 if same else 1)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT.name} ({len(page):,} bytes)")
