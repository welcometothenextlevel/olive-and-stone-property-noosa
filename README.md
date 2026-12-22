# Olive & Stone Property Noosa

Static website: plain HTML, CSS and vanilla JavaScript. No framework, and nothing to build or install to host it. GitHub Pages serves the files exactly as they are.

- Pages: the `.html` files in the root, `properties/`, `suburbs/` and `guides/`.
- Styles and script: `assets/css/style.css`, `assets/js/main.js`.
- Images, fonts and PDFs: `assets/img/`, `assets/fonts/`, `assets/docs/`.
- `GO-LIVE.md`: what to change when the site moves from preview to the real domain.
- `CREDITS.md`: every stock photo, with its source and photographer.

## Editing

Small text changes can be made directly in the HTML files.

The header, footer and repeated blocks are the same on every page. To change them everywhere at once, the optional authoring script in `_build/` regenerates all pages from one source (`python3 _build/build.py`, Python 3 only, no packages). GitHub Pages ignores the `_build/` folder. If you edit an HTML file by hand and later run the script, the script overwrites that file, so make the same change in `_build/` too.

The AML/CTF and Privacy pages are generated from `_build/content/aml.txt` and `_build/content/privacy.txt`, which hold the text exactly as supplied. Do not paraphrase them.
