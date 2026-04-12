# Anki Pipeline Scripts

Reusable scripts for scan-to-Anki generation.

## Files

- `extract_ocr.py`: Extracts OCR text from scanned PDF pages.
- `generate_scan_anki.py`: Builds a validated Anki CSV deck.
- `csv_to_apkg.py`: Converts a deck CSV into an Anki `.apkg` package.

## Typical workflow

1. Activate venv.
2. Run OCR extraction:
   - `c:/Chem/.venv/Scripts/python.exe tools/anki_pipeline/extract_ocr.py`
3. Generate CSV deck:
   - `c:/Chem/.venv/Scripts/python.exe tools/anki_pipeline/generate_scan_anki.py`
4. Build APKG for import:
   - `c:/Chem/.venv/Scripts/python.exe tools/anki_pipeline/csv_to_apkg.py`

Use the `.apkg` as the primary import artifact in Anki for reliable deck routing.
