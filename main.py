#!/usr/bin/env python3
"""One line muttered at an alarm clock by someone not getting up."""
import os
import sys

# The classic bargain: total life reform, starting in five minutes,
# offered with complete sincerity by a person who is currently
# horizontal and intends to stay that way.
LINE = (
    "Five more minutes and I will become a person who answers "
    "emails, pays taxes and respects you - just not at 6:30."
)
LIMIT = 160
OUTPUT_PATH = "/output/entry.txt"


def check(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters")
    return line


def main():
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
