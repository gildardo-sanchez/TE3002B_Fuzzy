#!/usr/bin/env python3
"""Export every pre-reading, assignment and the bibliography to PDF (pdf/*.pdf).

Needs:  pip install playwright && playwright install chromium
Run after build_package.py. If you are offline, set KATEX_DIR to a local copy of the KaTeX 'dist' folder.
"""
import os, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pdf"
OUT.mkdir(exist_ok=True)
pages = sorted((ROOT / "prereading").glob("*.html")) + sorted((ROOT / "assignments").glob("*.html")) + [ROOT / "references.html"]
katex_dir = os.environ.get("KATEX_DIR")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    if katex_dir:
        def route(r):
            url = r.request.url
            if "katex@" in url and "/dist/" in url:
                return r.fulfill(path=str(pathlib.Path(katex_dir) / url.split("/dist/", 1)[1]))
            if url.startswith("file://"):
                return r.continue_()
            return r.abort()
        page.route("**/*", route)
    for f in pages:
        page.goto(f.as_uri())
        page.wait_for_function("document.body.dataset.mathReady === '1'", timeout=15000)
        page.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
        page.pdf(path=str(OUT / (f.stem + ".pdf")), format="Letter", print_background=True,
                 margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
                 display_header_footer=True, header_template="<span></span>",
                 footer_template='<div style="font:8px Inter,sans-serif;color:#8a93a3;width:100%;text-align:center">'
                                 'TE3002B · Module 3 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        print("pdf", f.stem)
    browser.close()
