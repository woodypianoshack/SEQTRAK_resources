#!/usr/bin/env python3
"""Convert saved web articles (reference/web-articles/*.html) to Markdown.

Fetch first, e.g.:
  curl -sL -A "Mozilla/5.0" -o reference/web-articles/<slug>.html <url>
Needs: pip install markdownify beautifulsoup4
Usage: python3 scripts/convert_web.py
"""
import re
from pathlib import Path
from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "reference" / "web-articles"

for html in sorted(DIR.glob("*.html")):
    soup = BeautifulSoup(html.read_text(encoding="utf-8"), "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else html.stem
    canon = soup.find("link", rel="canonical")
    url = canon["href"] if canon else ""
    body = soup.select_one("div.uk-width-3-5\\@m") or soup.find("article") or soup.body  # yamahasynth.com article column
    for t in body.find_all(["script", "style", "nav", "form", "noscript", "svg", "iframe"]):
        t.decompose()
    md = markdownify(str(body), heading_style="ATX")
    md = re.sub(r"\n\s*\n\s*\n+", "\n\n", md).strip()
    out = html.with_suffix(".md")
    out.write_text(f"# {title}\n\nSource: {url}\nSaved from `{html.name}`.\n\n{md}\n", encoding="utf-8")
    print(f"{html.name} -> {out.name} ({len(md)} chars)")
