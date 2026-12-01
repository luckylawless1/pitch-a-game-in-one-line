#!/usr/bin/env python3
"""Write a one-line game pitch to $OUTPUT_DIR/entry.txt.

The pitch names the game and its hook in a single line: a detective
who interrogates suspects by forging their diaries, and every lie
she writes becomes true by morning. The program validates the line
against the bounty limits (1-140 characters, single line, not only
whitespace) before writing it, so a bad line fails loudly instead
of producing an invalid entry.
"""

import os
import sys

ENTRY = (
    "PAPER TRAIL: a detective who interrogates suspects by forging "
    "their diaries \u2014 and every lie she writes becomes true by morning."
)

OUTPUT_FILENAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(entry):
    """Check the pitch fits the bounty limits; exit non-zero if not."""
    stripped = entry.strip()
    if not stripped:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(stripped) < MIN_CHARS or len(stripped) > MAX_CHARS:
        print(
            "error: entry is %d chars, must be %d-%d"
            % (len(stripped), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in stripped or "\r" in stripped:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)


def main():
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
