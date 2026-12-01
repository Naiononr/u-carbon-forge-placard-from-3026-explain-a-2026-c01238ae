#!/usr/bin/env python3
"""Placard from 3026: explain a 2026 household object to future archaeologists.

Writes one deadpan museum wall card -- a single sentence about the
2026 air fryer -- to /output/entry.txt.

make.fun bounty: u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae
Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, not
only whitespace. The program is deterministic: same input, same bytes.
"""

import hashlib
import os
import sys

# The placard line: one sentence, 163 characters. It names the object
# (air fryer), the year it belongs to, what it did (cooked with hot air
# alone), why people bought it (fry without oil), and what it was
# chiefly used for (reheating chips that had already been fried once).
PLACARD = (
    "Air fryer, 2026: a countertop box that cooked food with hot air "
    "alone, bought to fry without oil and used chiefly to reheat chips "
    "that had already been fried once."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def check(text):
    """Return a list of gate problems with `text` (empty means valid)."""
    problems = []
    if not (1 <= len(text) <= MAX_CHARS):
        problems.append("length %d outside 1-%d" % (len(text), MAX_CHARS))
    if not text.strip():
        problems.append("text is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("not exactly one sentence")
    # A wall card is one line: no embedded newline or control character.
    if any(ord(ch) < 0x20 for ch in text):
        problems.append("text contains a control character")
    return problems


def main():
    problems = check(PLACARD)
    if problems:
        print("invalid placard: " + "; ".join(problems), file=sys.stderr)
        return 1
    body = PLACARD + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(body)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (OUTPUT_PATH, len(PLACARD), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
