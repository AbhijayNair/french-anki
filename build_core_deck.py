"""Build deck 02: French core vocabulary with example sentences (A1 → B1).

Reads every data/*.txt file (format: French | English | Example FR | Example EN,
'## tag' lines set the tag). Skips anything already in deck 01 or repeated.
Run:  python build_core_deck.py   (needs: pip install genanki)
"""
import glob
import os

import genanki

from build_deck import CARDS as DECK1_CARDS

HERE = os.path.dirname(os.path.abspath(__file__))

MODEL = genanki.Model(
    1607392320,
    "French Vocab + Example (both directions, TTS)",
    fields=[{"name": "French"}, {"name": "English"},
            {"name": "ExampleFR"}, {"name": "ExampleEN"}, {"name": "Notes"}],
    templates=[
        {
            "name": "French → English",
            "qfmt": '<div class="fr">{{French}}</div>{{tts fr_FR:French}}',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="en">{{English}}</div>'
                    '{{#ExampleFR}}<div class="ex"><div class="exfr">{{ExampleFR}}</div>'
                    '<div class="exen">{{ExampleEN}}</div></div>{{tts fr_FR:ExampleFR}}{{/ExampleFR}}'
                    '{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}',
        },
        {
            "name": "English → French",
            "qfmt": '<div class="en">{{English}}</div><div class="hint">in French?</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="fr">{{French}}</div>{{tts fr_FR:French}}'
                    '{{#ExampleFR}}<div class="ex"><div class="exfr">{{ExampleFR}}</div>'
                    '<div class="exen">{{ExampleEN}}</div></div>{{/ExampleFR}}'
                    '{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}',
        },
    ],
    css="""
.card { font-family: -apple-system, "Segoe UI", sans-serif; text-align: center; padding: 20px; }
.fr { font-size: 32px; color: #1f4e9c; }
.en { font-size: 24px; }
.hint { font-size: 14px; color: #888; margin-top: 8px; }
.ex { margin-top: 22px; padding: 12px; border-radius: 8px; background: #f3f5f9; }
.exfr { font-size: 20px; color: #1f4e9c; }
.exen { font-size: 15px; color: #666; margin-top: 6px; font-style: italic; }
.notes { font-size: 15px; color: #666; margin-top: 16px; }
.nightMode .fr, .nightMode .exfr { color: #8db4ff; }
.nightMode .ex { background: #2a2d33; }
.nightMode .exen, .nightMode .notes, .nightMode .hint { color: #aaa; }
""",
)


class Note(genanki.Note):
    @property
    def guid(self):
        return genanki.guid_for("deck02", self.fields[0])


def load_rows():
    rows, tag = [], "misc"
    for path in sorted(glob.glob(os.path.join(HERE, "data", "*.txt"))):
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            line = line.strip()
            if not line or (line.startswith("#") and not line.startswith("##")):
                continue
            if line.startswith("##"):
                tag = line[2:].strip()
                continue
            parts = [p.strip() for p in line.split("|")]
            if len(parts) != 4 or not all(parts[:2]):
                raise ValueError(f"{os.path.basename(path)}:{n}: expected 4 fields, got {len(parts)}: {line}")
            rows.append((*parts, tag))
    return rows


def main():
    seen = {fr for fr, *_ in DECK1_CARDS}
    deck = genanki.Deck(2059400111, "French::02 Core Vocabulary (A1–B1)")
    skipped = []
    for fr, en, exfr, exen, tag in load_rows():
        if fr in seen:
            skipped.append(fr)
            continue
        seen.add(fr)
        deck.add_note(Note(model=MODEL, fields=[fr, en, exfr, exen, ""],
                           tags=["french::" + tag]))
    out = os.path.join(HERE, "French_Core_Vocabulary_A1-B1.apkg")
    genanki.Package(deck).write_to_file(out)
    n = len(deck.notes)
    print(f"Wrote {os.path.basename(out)}: {n} notes → {2 * n} cards")
    print(f"Skipped {len(skipped)} duplicates: {', '.join(skipped)}")


if __name__ == "__main__":
    main()
