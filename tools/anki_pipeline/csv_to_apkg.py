import csv
import hashlib
from pathlib import Path

import genanki

CSV_PATH = Path("anki/module13_mixtures_solutions_aathira_2026_04_11_1946.csv")
APKG_PATH = CSV_PATH.with_suffix(".apkg")


def stable_id(text, digits=10):
    h = hashlib.sha1(text.encode("utf-8")).hexdigest()
    return int(h[:digits], 16)


rows = []
with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

if not rows:
    raise ValueError("CSV is empty")

deck_name = rows[0]["Deck"]
for r in rows:
    if r["Deck"] != deck_name:
        raise ValueError("CSV has multiple deck names; this script expects one deck per file")

model_id = stable_id(f"model::{deck_name}")
deck_id = stable_id(f"deck::{deck_name}")

model = genanki.Model(
    model_id,
    "Basic Front Back",
    fields=[
        {"name": "Front"},
        {"name": "Back"},
    ],
    templates=[
        {
            "name": "Card 1",
            "qfmt": "{{Front}}",
            "afmt": "{{FrontSide}}<hr id=answer>{{Back}}",
        }
    ],
)

deck = genanki.Deck(deck_id, deck_name)

for row in rows:
    note = genanki.Note(
        model=model,
        fields=[row["Front"], row["Back"]],
        tags=row["Tags"].split(),
    )
    deck.add_note(note)

pkg = genanki.Package(deck)
pkg.write_to_file(str(APKG_PATH))

print(f"Wrote {APKG_PATH}")
print(f"Deck: {deck_name}")
print(f"Cards: {len(rows)}")
