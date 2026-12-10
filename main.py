#!/usr/bin/env python3
"""Funniest error message for an everyday human problem.

Writes a single-sentence error message (at most 25 words, with a
realistic error code) to /output/entry.txt.

The joke: every laundry day, the dryer quietly eats one sock. The
message reports it the way a real system would -- a deadpan 404, a
successful dryer, and a sock that has simply left the pair for good.
"""

import os
import sys

# The entry: one sentence, 18 words, 114 characters.
ENTRY = (
    "ERR_SOCK_404: The dryer completed successfully, but one sock "
    "could not be found and has permanently left the pair."
)

MAX_WORDS = 25
MAX_CHARS = 180


def word_count(text: str) -> int:
    """Count words the way a reader would: split on whitespace."""
    return len(text.split())


def sentence_count(text: str) -> int:
    """Count sentence-ending punctuation marks in the text."""
    return sum(text.count(mark) for mark in ".!?")


def validate(text: str) -> list[str]:
    """Check the entry against the competition's own rules.

    Returns a list of problems; an empty list means the entry is valid.
    """
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if word_count(text) > MAX_WORDS:
        problems.append(f"entry is {word_count(text)} words, over the {MAX_WORDS} cap")
    if sentence_count(text) != 1:
        problems.append(f"entry has {sentence_count(text)} sentences, must be exactly 1")
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars, {word_count(ENTRY)} words to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
