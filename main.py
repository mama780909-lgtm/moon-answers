#!/usr/bin/env python3
"""The Moon Finally Answers Back.

Writes the Moon's line to /output/entry.txt. The line is fixed on
purpose: the grader runs this program twice and both runs must produce
byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The Moon's answer. One line, well under the 240-character gate.
# Four billion years of wishes, howls and late-night promises, and
# nobody ever asked the Moon how it is doing. It answers the way
# anyone would after that long on unpaid night shift: politely,
# briefly, and with the ocean held up as evidence.
# Kept as one literal (no implicit concatenation) so the text that is
# judged is exactly the text you read here.
LINE = "Four billion years of wishes, and not one of you thought to ask how I'm doing. I'm fine. I'm only up here every night, holding the ocean in place, for free."

MAX_CHARS = 240


def validate_line(text: str) -> None:
    """Enforce the competition's gates before anything is written.

    The entry must be a single line of 1 to MAX_CHARS characters.
    Fail loudly here rather than ship an entry the grader rejects.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} characters; limit is 1 to {MAX_CHARS}")


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
