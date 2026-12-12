# French Anki Decks

Two French vocabulary decks for [Anki](https://apps.ankiweb.net/), generated with Python and [genanki](https://github.com/kerrickstaley/genanki). Aimed at getting from zero to roughly B1, with an eye on the TEF/TCF Canada exams (target: NCLC 7).

| Deck | Notes | Cards | Contents |
|---|---|---|---|
| `French_Beginner_Core.apkg` | 222 | 444 | Greetings, survival phrases, pronouns, core verbs with conjugations, numbers, days, months, colours, basic nouns |
| `French_Core_Vocabulary_A1-B1.apkg` | 921 | 1,842 | Verbs, nouns, adjectives, adverbs, connectors, opinion phrases, formal-letter phrases. Every entry has an example sentence |

Every note makes two cards: **French → English** and **English → French**. Nouns include their article (`la maison`, `l'eau (f.)`) so you learn the gender along with the word. Cards are read aloud with Anki's built-in text-to-speech, so there are no audio files to download.

## Using the decks

1. Install [Anki](https://apps.ankiweb.net/) (version 2.1.50 or newer is needed for text-to-speech).
2. Double-click an `.apkg` file, or in Anki go to **File → Import**.
3. The decks appear under **French::01 Beginner Core** and **French::02 Core Vocabulary (A1–B1)**.

**Text-to-speech:** this uses your system's French voice. On Windows, add one under **Settings → Time & Language → Speech → Add voices → Français (France)**.

**Suggested settings:** set **10 new notes a day** in total across both decks (that's about 20 new cards, because each note makes two). Start with deck 01. If reviews start to pile up, suspend the English → French cards for a while: Browse → search `card:2` → Suspend.

## Rebuilding / adding words

You need Python 3 and genanki:

```bash
pip install genanki
```

### Deck 01 (beginner)

The words are kept in the `CARDS` list inside `build_deck.py`. Each entry has this form:

```python
("French", "English", "Notes", "tag"),
```

Then rebuild:

```bash
python build_deck.py
```

### Deck 02 (core vocabulary)

The words are in the `data/*.txt` files, one entry per line:

```
French | English | Example sentence (FR) | Example sentence (EN)
```

- A line starting with `## tag` sets the tag for every line after it (tags become `french::<tag>` in Anki).
- A line starting with a single `#` is a comment.
- Any entry that's already in deck 01, or repeated in the data files, is skipped automatically.

Then rebuild:

```bash
python build_core_deck.py
```

### Re-importing

Each note's ID is based on its French text. If you import a rebuilt deck, Anki **updates** the notes you already have, and your review history is kept. Only new words are added. If you change the French text of an entry, Anki treats it as a new note.

## Project structure

```
french-anki/
├── build_deck.py                        # Deck 01 data + builder
├── build_core_deck.py                   # Deck 02 builder (reads data/)
├── data/
│   ├── 01_verbs.txt
│   ├── 02_nouns_people_life.txt
│   ├── 03_nouns_world.txt
│   ├── 04_adjectives_adverbs.txt
│   └── 05_society_exam.txt
├── French_Beginner_Core.apkg            # Built deck 01
└── French_Core_Vocabulary_A1-B1.apkg    # Built deck 02
```
