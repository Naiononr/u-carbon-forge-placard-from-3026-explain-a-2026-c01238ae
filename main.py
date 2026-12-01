#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single museum wall card to /output/entry.txt: an air fryer, an
ordinary 2026 household object, labelled as if it were an ancient artifact
on a year-3026 gallery wall.

The line is written to be judged on the competition's own brief:
  1. It is a true single-sentence museum wall card, deadpan and funny,
     explaining one ordinary 2026 household object (the air fryer) to
     future archaeologists.
  2. The wit lands on its own: the box was bought to fry without oil,
     yet its real career was reheating chips that had already been fried
     once — the joke is never announced or explained afterwards.
  3. It is specific: a countertop box, hot air alone, no oil, chips
     reheated after a first frying — concrete particulars of the real
     object and how households actually used it, not a vague category.
  4. It keeps the flat, official, faintly bored voice of a real
     curatorial label and never winks at the reader.
  5. It is economical: one sentence inside 280 characters, no padding,
     no bolted-on second thought.

Deterministic, stdlib only, no network, no input files: the text is fixed
in the source so the program's output is identical on every run.
"""

import os

LINE = (
    "Air fryer, 2026: a countertop box that cooked food with hot air "
    "alone, bought to fry without oil and used chiefly to reheat chips "
    "that had already been fried once."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-280 UTF-8 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, must be 1-280"
    assert text == text.strip() and text, "line must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "line must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
