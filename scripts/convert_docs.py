#!/usr/bin/env python3
"""Convert the Yamaha PDFs in reference/yamaha-docs/ to Markdown.

Outputs are written next to the sources (reference/ is git-ignored):
  *.pdf -> <name>.md  (one "<!-- page N -->" marker per PDF page)

Needs: pip install -r scripts/requirements.txt
Usage: python3 scripts/convert_docs.py [file.pdf ...]
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "reference" / "yamaha-docs"


def convert_pdf(pdf: Path):
    import pymupdf4llm
    chunks = pymupdf4llm.to_markdown(str(pdf), page_chunks=True, show_progress=False)
    out = [f"# {pdf.stem}\n", f"Converted from `{pdf.name}`. Page markers refer to the PDF page number.\n"]
    for i, ch in enumerate(chunks, 1):
        out.append(f"\n<!-- page {i} -->\n")
        out.append(ch["text"].strip() + "\n")
    text = re.sub(r"\n{3,}", "\n\n", "".join(out))
    pdf.with_suffix(".md").write_text(text, encoding="utf-8")
    print(f"{pdf.name}: {len(chunks)} pages -> {pdf.with_suffix('.md').name}")


if __name__ == "__main__":
    files = [Path(a) for a in sys.argv[1:]] or sorted(DOCS.glob("*.pdf"))
    for p in files:
        convert_pdf(p)
