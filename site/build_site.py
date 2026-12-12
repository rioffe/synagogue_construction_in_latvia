#!/usr/bin/env python3
"""Build the GitHub Pages site for 'Synagogue Construction in Latvia' into docs/.

Renders each translation (and the landing page) with pandoc using a custom
template that puts the table of contents in a left sidebar (right sidebar
for RTL languages). Copies the appendix images and the original PDF into
docs/ so the site is fully self-contained.

Usage: python3 site/build_site.py
"""
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE = REPO / "site"
OUT = REPO / "docs"
TRANS = REPO / "translation"
ORIGINAL_PDF = REPO / "Sinagogu_celtnieciba_Latvija.pdf"

PANDOC = shutil.which("pandoc") or "/opt/homebrew/bin/pandoc"

LANGS = {
    "LV": dict(page="Synagogue_Construction_in_Latvia_LV.html", label="Latviešu",
               title="Sinagogu celtniecība Latvijā — oriģinālteksts",
               toc_title="Saturārs", lang="lv", dir="ltr"),
    "EN": dict(page="Synagogue_Construction_in_Latvia_EN.html", label="English",
               title="Synagogue Construction in Latvia — English",
               toc_title="Contents", lang="en", dir="ltr"),
    "DE": dict(page="Synagogue_Construction_in_Latvia_DE.html", label="Deutsch",
               title="Synagogenbau in Lettland — Deutsch",
               toc_title="Inhalt", lang="de", dir="ltr"),
    "RU": dict(page="Synagogue_Construction_in_Latvia_RU.html", label="Русский",
               title="Строительство синагог в Латвии — Русский",
               toc_title="Содержание", lang="ru", dir="ltr"),
    "HE": dict(page="Synagogue_Construction_in_Latvia_HE.html", label="עברית",
               title="בניית בתי כנסת בלטביה — עברית",
               toc_title="תוכן עניינים", lang="he", dir="rtl"),
    "YI": dict(page="Synagogue_Construction_in_Latvia_YI.html", label="ייִדיש",
               title="סינאָגאָ־בוי אין לעטלאַנד — ייִדיש",
               toc_title="אינהאַלט", lang="yi", dir="rtl"),
}
ORDER = ["LV", "EN", "DE", "RU", "HE", "YI"]


def nav_html(current=None):
    parts = []
    for code in ORDER:
        L = LANGS[code]
        cls = ' class="active"' if current == code else ""
        parts.append(f'<a href="{L["page"]}"{cls}>{L["label"]}</a>')
    cls = ' class="original active"' if current == "original" else ' class="original"'
    parts.append(f'<a href="original.html"{cls}>Original PDF</a>')
    return "\n    ".join(parts)


def _norm(s):
    """Normalize an anchor for fuzzy matching: drop combining marks, casefold."""
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.casefold()


def fix_internal_links(html):
    """Rewrite href="#..." links that do not match any id in the document.

    pandoc's slugify strips combining marks (e.g. Yiddish nikud) from heading
    ids, while the Markdown sources may link with them; map each broken link
    onto the unique id that matches once combining marks are ignored.
    """
    ids = set(re.findall(r'id="([^"]+)"', html))
    by_norm = {}
    for i in ids:
        by_norm.setdefault(_norm(i), []).append(i)

    def repl(m):
        target = m.group(1)
        if target in ids:
            return m.group(0)
        cands = by_norm.get(_norm(target), [])
        if len(cands) == 1:
            return m.group(0).replace("#" + target, "#" + cands[0])
        return m.group(0)

    return re.sub(r'href="#([^"]+)"', repl, html)


def find_broken_anchors(html):
    ids = set(re.findall(r'id="([^"]+)"', html))
    links = set(re.findall(r'href="#([^"]+)"', html))
    return sorted(links - ids)


def run_pandoc(md_text, out_page, *, title, toc_title, lang, dirn, with_toc=True):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(md_text)
        tmp = Path(f.name)
    cmd = [PANDOC, str(tmp), "-f", "markdown", "-t", "html5", "--standalone",
           "--template", str(SITE / "template.html5"),
           "-M", f"title={title}",
           "-V", f"lang={lang}", "-V", f"dir={dirn}"]
    if with_toc:
        cmd += ["--toc", "--toc-depth=3", "-M", f"toc-title={toc_title}"]
    cmd += ["-o", str(out_page)]
    subprocess.run(cmd, check=True)
    tmp.unlink()
    html = out_page.read_text(encoding="utf-8")
    # inject the language switcher into the template placeholder
    current = None
    for code in ORDER:
        if LANGS[code]["page"] == out_page.name:
            current = code
    html = html.replace("<!--NAV-->", nav_html(current))
    # repair internal anchors that pandoc's slugify would not produce verbatim
    html = fix_internal_links(html)
    out_page.write_text(html, encoding="utf-8")
    return find_broken_anchors(html)


def rewrite_md_links(text):
    """Point cross-references between translations at the generated pages."""
    return re.sub(r"Synagogue_Construction_in_Latvia_(LV|EN|DE|RU|HE|YI)\.md",
                  r"Synagogue_Construction_in_Latvia_\1.html", text)


def build_original_page():
    page = OUT / "original.html"
    html = f"""<!DOCTYPE html>
<html lang="lv" dir="ltr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Original document · Sinagogu celtniecība Latvijā</title>
<link rel="stylesheet" href="style.css" />
</head>
<body>
<header class="site-header">
  <a class="site-title" href="index.html">Sinagogu celtniecība Latvijā</a>
  <nav class="lang-switch" aria-label="Versions">
    {nav_html("original")}
  </nav>
</header>
<main class="content original-page">
<h1>Sinagogu celtniecība Latvijā — original document</h1>
<p>Scanned PDF of Līva Dreimane's 2013 bachelor's paper (27 pp., Riga 2013), in
Latvian. If the viewer below does not load, <a href="Sinagogu_celtnieciba_Latvija.pdf" target="_blank" rel="noopener">open the PDF in a new tab</a>
or <a href="Sinagogu_celtnieciba_Latvija.pdf" download>download it</a>.</p>
<iframe class="pdf-embed" src="Sinagogu_celtnieciba_Latvija.pdf" title="Sinagogu celtniecība Latvijā (original PDF)"></iframe>
</main>
<footer class="site-footer">
  <p>Līva Dreimane, <i>Sinagogu celtniecība Latvijā</i> (Riga 2013) — digitized edition and translations into six languages.</p>
</footer>
</body>
</html>
"""
    page.write_text(html, encoding="utf-8")


def main():
    if shutil.which("pandoc") is None and not Path(PANDOC).exists():
        sys.exit("pandoc not found — install it (e.g. brew install pandoc)")

    OUT.mkdir(exist_ok=True)

    # assets
    shutil.copy2(SITE / "style.css", OUT / "style.css")
    shutil.copy2(ORIGINAL_PDF, OUT / ORIGINAL_PDF.name)
    img_src = TRANS / "images"
    if img_src.is_dir():
        shutil.copytree(img_src, OUT / "images", dirs_exist_ok=True)
    (OUT / ".nojekyll").write_text("")

    # translation pages
    problems = 0
    for code in ORDER:
        L = LANGS[code]
        md = (TRANS / f"Synagogue_Construction_in_Latvia_{code}.md").read_text(encoding="utf-8")
        md = rewrite_md_links(md)
        broken = run_pandoc(md, OUT / L["page"], title=L["title"], toc_title=L["toc_title"],
                            lang=L["lang"], dirn=L["dir"], with_toc=True)
        problems += len(broken)
        if broken:
            print(f"built {L['page']} — WARNING: {len(broken)} broken anchor(s): {broken[:5]}")
        else:
            print(f"built {L['page']}")

    # landing page
    index_md = (SITE / "index.md").read_text(encoding="utf-8")
    run_pandoc(index_md, OUT / "index.html",
               title="Synagogue Construction in Latvia", toc_title="",
               lang="en", dirn="ltr", with_toc=False)
    print("built index.html")

    # original document page
    build_original_page()
    print("built original.html")
    tail = f" — {problems} broken anchor(s) remain" if problems else " — no broken anchors"
    print(f"site written to {OUT}{tail}")


if __name__ == "__main__":
    main()
