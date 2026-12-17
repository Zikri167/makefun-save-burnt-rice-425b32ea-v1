#!/usr/bin/env python3
"""Write a three-step rescue plan for the unburnt top layer of rice."""

import os
import re
import sys

ENTRY = (
    "1. Lid on, pot off the burner, base cooled on a damp towel; no stirring. "
    "2. Spoon fluffy top rice into a warm bowl, stopping before any tan grains or crust appear. "
    "3. Lay a bread slice over it, lid 5 minutes for the burnt smell, discard, then loosen grains with a fork.\n"
)


def check(text):
    """Refuse anything that is not exactly three ordered, filled steps."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters; the limit is 1-280")
    text.encode("utf-8")  # raises if the text cannot be stored as UTF-8
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("entry contains a control character")
    marks = list(re.finditer(r"(?:^|\s)([0-9]+)\.\s", text))
    numbers = [int(m.group(1)) for m in marks]
    if numbers != [1, 2, 3]:
        raise ValueError(f"expected steps [1, 2, 3] in order, found {numbers}")
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(text)
        if not text[mark.end():end].strip(" .\n"):
            raise ValueError(f"step {numbers[index]} has no instruction")


def main():
    check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
