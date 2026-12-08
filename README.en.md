# Waqt — brand, campaign and operations pack

The complete pack for Waqt: identity assets, artwork, the brand book, the portfolio, the operations
dossier, a campaign model workbook, and the Python generators that rebuild the artwork and the PDFs.

## What is here
- `identity/` — logo lockups and the identity board (SVG plus PNG).
- `artworks/` — the campaign artwork set.
- `documents/` — the Word documents that ship with the pack.
- `brandbook-pages/`, `portfolio-pages/`, `operations-pages/` — the page images the PDFs are built from.
- `sources/` — the Python generators.
- `fonts/` — the fonts the SVGs and PDFs need.
- `waqt-brandbook.pdf`, `waqt-portfolio.pdf`, `waqt-operations-dossier.pdf`, `waqt-campaign-model.xlsx`.

## Note on this snapshot
This is the earlier of the two source trees that existed in the author's Drive: the newer
`waqt-source-tree.zip` can no longer be downloaded (the file returns 404), so the pack here is the one
that is still retrievable. Nothing has been added to it.

## Rebuild
Python 3 with Pillow, python-docx and xlsxwriter, plus ffmpeg where video is involved. Run the scripts in
`sources/` from any directory; outputs land relative to their parent folder. The Arabic README
(`README-ar.md`) is the original.
