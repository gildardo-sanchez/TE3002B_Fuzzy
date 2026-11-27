#!/usr/bin/env python3
"""Build the study package: src/**/*.md -> HTML pages + index.html + labs.zip.

Usage:  python3 build_package.py            (needs: pip install markdown pymdown-extensions)
Optional PDF export of every page:  python3 export_pdfs.py   (needs Playwright + Chromium)
"""
import html, pathlib, re, zipfile
import markdown

ROOT = pathlib.Path(__file__).resolve().parent
KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist"

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · TE3002B</title>
<link rel="stylesheet" href="{up}../assets/css/theme.css">
<link rel="stylesheet" href="{up}package.css">
<link rel="stylesheet" href="{katex}/katex.min.css">
</head>
<body class="doc {kind}">
<nav class="topnav"><a href="{up}index.html">⌂ Study package</a><a href="{up}../index.html">Slides</a>{pdf_link}</nav>
<main class="prose">
{meta}
{body}
</main>
<footer class="foot">TE3002B · Module 3 · Intelligent Control — Dr. Gildardo Sánchez Ante · Tecnológico de Monterrey</footer>
<script defer src="{katex}/katex.min.js"></script>
<script defer src="{katex}/contrib/auto-render.min.js"></script>
<script>
document.addEventListener('DOMContentLoaded', () => {{
  renderMathInElement(document.body, {{ delimiters: [
    {{left: '$$', right: '$$', display: true}}, {{left: '\\\\[', right: '\\\\]', display: true}},
    {{left: '\\\\(', right: '\\\\)', display: false}}, {{left: '$', right: '$', display: false}}],
    ignoredTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] }});
  document.body.dataset.mathReady = '1';
}});
</script>
</body>
</html>
"""


def parse(md_path):
    text = md_path.read_text(encoding="utf-8")
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        text = text[m.end():]
    return meta, text


def to_html(text):
    text = text.replace("<details>", '<details markdown="1">')   # let Markdown work inside answers
    return markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "pymdownx.arithmatex", "md_in_html", "sane_lists", "attr_list"],
        extension_configs={"pymdownx.arithmatex": {"generic": True}},
    )


def deck_links(meta, up):
    decks = [d.strip() for d in meta.get("decks", "").split(",") if d.strip()]
    return " · ".join(f'<a href="{up}../decks/{d}.html">deck {d[:2]}</a>' for d in decks)


def build_page(md_path, out_dir, up="../"):
    meta, text = parse(md_path)
    body = to_html(text)
    kind = meta.get("kind", "page")
    chips = []
    if kind == "prereading":
        chips = [f"Week {meta['week']} · Session {meta['session']}", f"⏱ {meta['time']}", deck_links(meta, up)]
    elif kind == "assignment":
        chips = [f"Week {meta['week']} · Session {meta['session']}", meta["mode"], f"⏱ {meta['time']}",
                 f'<a href="{up}labs/{meta["code"]}">{meta["code"]}</a>']
    meta_html = ('<div class="chips">' + "".join(f"<span>{c}</span>" for c in chips if c) + "</div>") if chips else ""
    out = out_dir / (md_path.stem + ".html")
    pdf = f'<a href="{up}pdf/{md_path.stem}.pdf">⇩ PDF</a>' if kind in ("prereading", "assignment", "reference") else ""
    out.write_text(PAGE.format(title=html.escape(meta.get("title", md_path.stem)), up=up, katex=KATEX, kind=kind,
                               meta=meta_html, body=body, pdf_link=pdf), encoding="utf-8")
    return meta, out


def build_index(pre, asg):
    weeks = {}
    for (m, p) in pre:
        weeks.setdefault(m["week"], []).append(("pre", m, p))
    for (m, p) in asg:
        weeks.setdefault(m["week"], []).append(("asg", m, p))
    rows = []
    for w in sorted(weeks, key=int):
        items = sorted(weeks[w], key=lambda t: (int(t[1]["session"]), t[0] != "pre"))
        cards = []
        for kind, m, p in items:
            rel = p.relative_to(ROOT).as_posix()
            stem = p.stem
            if kind == "pre":
                cards.append(f'<div class="item pre"><span class="k">Pre-reading · Session {m["session"]}</span>'
                             f'<a class="t" href="{rel}">{html.escape(m["title"])}</a>'
                             f'<small>⏱ {m["time"]} · <a href="pdf/{stem}.pdf">PDF</a></small></div>')
            else:
                cards.append(f'<div class="item asg"><span class="k">Assignment {stem[:3]} · {m["mode"]}</span>'
                             f'<a class="t" href="{rel}">{html.escape(m["title"])}</a>'
                             f'<small>⏱ {m["time"]} · <a href="pdf/{stem}.pdf">PDF</a> · <a href="labs/{m["code"]}"><code>{m["code"]}</code></a></small></div>')
        rows.append(f'<section class="week"><h2>Week {w}</h2><div class="grid">{"".join(cards)}</div></section>')
    page = (ROOT / "index.template.html").read_text(encoding="utf-8").replace("{{WEEKS}}", "\n".join(rows))
    (ROOT / "index.html").write_text(page, encoding="utf-8")


def build_labs_zip():
    z = ROOT / "labs.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        for p in sorted((ROOT / "labs").rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts:
                f.write(p, pathlib.Path("labs") / p.relative_to(ROOT / "labs"))
    return z


if __name__ == "__main__":
    (ROOT / "prereading").mkdir(exist_ok=True)
    (ROOT / "assignments").mkdir(exist_ok=True)
    pre = [build_page(p, ROOT / "prereading") for p in sorted((ROOT / "src/prereading").glob("*.md"))]
    asg = [build_page(p, ROOT / "assignments") for p in sorted((ROOT / "src/assignments").glob("*.md"))]
    build_page(ROOT / "src/references.md", ROOT, up="")
    build_index(pre, asg)
    print("pages:", len(pre) + len(asg) + 1, "| labs.zip:", build_labs_zip().stat().st_size, "bytes")
