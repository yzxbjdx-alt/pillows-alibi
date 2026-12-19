#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry.

Writes the pillow's one-line defence to /output/entry.txt.
The contest gate accepts a single line of 1 to 160 characters.
"""

import os
import sys

ENTRY = (
    "You drooled on me for six years and never once asked my name. "
    "This morning I collected: 47 minutes, with interest."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

# The beats the joke cannot lose: the pillow's long-held grudge
# (six years of drool, never asked its name) and the second-beat
# collection, priced in minutes and charged with interest.
REQUIRED_ANCHORS = ("drooled on me", "six years", "asked my name",
                    "I collected", "47 minutes", "with interest")


def normalise(line):
    """Collapse any run of whitespace to single spaces and trim the ends.

    Guards the single-line gate against an accidental newline or double
    space creeping into the entry when it is edited later.
    """
    return " ".join(line.split())


def validate(line):
    """Check the entry against the contest gate. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("entry is empty")
    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    for anchor in REQUIRED_ANCHORS:
        if anchor not in line:
            problems.append("entry is missing its anchor %r" % anchor)
    if not line.endswith("."):
        problems.append("entry should end with a full stop, deadpan")
    return problems


def main():
    entry = normalise(ENTRY)
    problems = validate(entry)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry)

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
