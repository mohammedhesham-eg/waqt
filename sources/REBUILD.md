# Rebuilding WAQT campaign assets

The final delivered PDFs, XLSX, PNGs and MP4 are ready to use as concept-study assets. This source folder is optional. The hosted case-study page is not included as reusable source.

Requirements: Python 3, Pillow with RAQM Arabic shaping, openpyxl, python-docx, LibreOffice and ffmpeg. Use the bundled fonts. No paid service is required. Software installation and local licensing remain your responsibility.

Run from this archive's waqt folder:

```sh
python sources/build_campaign.py rebuilt
mkdir -p rebuilt/model/recalculated
libreoffice --headless --convert-to xlsx --outdir rebuilt/model/recalculated rebuilt/model/waqt-campaign-model.xlsx
python sources/finalize_campaign.py rebuilt
python sources/rebuild_video.py rebuilt
```

The build creates editable SVG artwork, PNG exports, DOCX review drafts, three PDFs, the input workbook and six motion scene images. The finalizer adds the final palette, static character and filmstrip to the portfolio. LibreOffice recalculates workbook formulas; use the recalculated root workbook rather than the intermediate model workbook. The video rebuild produces six five-second shots, 1080x1920 at 25fps, without audio. Encoding bytes can differ between versions.

Keep the original final assets until you inspect a rebuild. Rebuilding does not validate commercial product claims, the trademark, tax treatment or contracts. The supplied character is static artwork, not a speaking avatar. The proposed voiceover is text only. Financial figures are authored illustrations and do not show actual performance or savings.

SHA256.json identifies the delivered files. It excludes itself. No external campaign has been launched and no purchase, hiring or third-party communication is part of this package.
