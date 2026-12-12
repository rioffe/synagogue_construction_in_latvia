# Synagogue Construction in Latvia — *Sinagogu celtniecība Latvijā*

A digitized edition of, and translations into six languages for, Līva Dreimane's 2013 bachelor's paper (*referāts*), University of Latvia, Faculty of History and Philosophy, Department of the History of Latvia and Modern & Newest History of Eastern Europe. The paper surveys synagogue construction across Latvia in the 18th–20th centuries; its §3.3 contains one of the most detailed available descriptions of the **Great Choral Synagogue of Riga** (1871–1941), destroyed in the Holocaust.

## Original document

- **[Sinagogu_celtnieciba_Latvija.pdf](Sinagogu_celtnieciba_Latvija.pdf)** — the original PDF (27 pp., Riga 2013, in Latvian)

## Translations

Each translation is Latvian → target language, machine-assisted and faithful to the original; bracketed insertions `[...]` are the translator's additions, and unambiguous typos in the original have been silently corrected. Every document cross-references all five other versions in its header.

| Language | Markdown | PDF |
| --- | --- | --- |
| Latviešu *(original text, structured rendering)* | [Synagogue_Construction_in_Latvia_LV.md](translation/Synagogue_Construction_in_Latvia_LV.md) | [PDF](translation/Synagogue_Construction_in_Latvia_LV.pdf) |
| English | [Synagogue_Construction_in_Latvia_EN.md](translation/Synagogue_Construction_in_Latvia_EN.md) | [PDF](translation/Synagogue_Construction_in_Latvia_EN.pdf) |
| Deutsch | [Synagogue_Construction_in_Latvia_DE.md](translation/Synagogue_Construction_in_Latvia_DE.md) | [PDF](translation/Synagogue_Construction_in_Latvia_DE.pdf) |
| Русский | [Synagogue_Construction_in_Latvia_RU.md](translation/Synagogue_Construction_in_Latvia_RU.md) | [PDF](translation/Synagogue_Construction_in_Latvia_RU.pdf) |
| עברית *(Hebrew)* | [Synagogue_Construction_in_Latvia_HE.md](translation/Synagogue_Construction_in_Latvia_HE.md) | [PDF](translation/Synagogue_Construction_in_Latvia_HE.pdf) |
| ייִדיש *(Yiddish)* | [Synagogue_Construction_in_Latvia_YI.md](translation/Synagogue_Construction_in_Latvia_YI.md) | [PDF](translation/Synagogue_Construction_in_Latvia_YI.pdf) |

## Repository layout

- `Sinagogu_celtnieciba_Latvija.pdf` — the original paper
- `translation/*.md` — the original text (LV) and its five translations, with the interlinked “see also” headers
- `translation/images/` — the paper's 24 appendix plates plus two page renderings, extracted from the original PDF. The plates are reproduced from G. Smirins (comp.), *Latvijas sinagogas un rabīni* (2004); all show building exteriors except the interiors of the Kuldīga Great Synagogue (plate 7) and the Preiļi New Synagogue (plate 20)
- `translation/Makefile` — rebuilds all six PDFs from the Markdown sources

## Rebuilding the PDFs

The PDFs are rendered with [spec2pdf.sh](https://github.com/rioffe/speccheck/blob/main/spec2pdf.sh) from the [speccheck](https://github.com/rioffe/speccheck) project — pandoc + XeLaTeX, with a table of contents, mermaid support, and clickable cross-references on by default. Install it (and its dependencies) via that repository's `install.sh --spec2pdf`, which places it at `~/.local/bin/spec2pdf.sh`.

```bash
cd translation
make            # rebuild all six PDFs
make status     # show which PDFs are stale
```

## Notes

- Dreimane gives the number of Jews burned in the Great Choral Synagogue of Riga in 1941 as “approximately 400”; Angrick/Klein and the memorial site give ~300. The translations preserve the figure as printed in the original and note the discrepancy in their editorial notes.

## GitHub Pages site

This repository also serves a website from `docs/`:

- **Site:** <https://rioffe.github.io/synagogue_construction_in_latvia/>
- The landing page lets the reader pick one of the six translations or view
  the original document (embedded scanned PDF). Every translation page shows
  its table of contents in a left sidebar — on the right for the RTL
  languages (Hebrew, Yiddish) — plus a language switcher in the header that
  is always one click away from the other five versions.

The site sources live in `site/` (`template.html5`, `style.css`, `index.md`,
`build_site.py`). `build_site.py` renders each Markdown translation with
pandoc into `docs/`, repairs internal anchors, and copies the appendix
images and the original PDF so the site is fully self-contained:

```bash
python3 site/build_site.py   # requires pandoc; regenerates docs/
```

To preview locally: `cd docs && python3 -m http.server` and open
<http://localhost:8000/>.
