#!/usr/bin/env python3
"""A one-sentence product review of being human."""

from pathlib import Path

# One sentence, product-review shaped: why I signed up, why I cannot
# cancel, and the star rating it all adds up to.
BEATS = (
    "Came for opposable thumbs,",
    "stayed because cancelling requires remembering a password I set in childhood",
    "and the snacks keep renewing themselves: ★★★☆☆",
)


MAX_CHARS = 180  # the gate's cap for this bounty
MAX_WORDS = 25  # the brief's word cap, star rating included


def build_line(beats=BEATS):
    line = " ".join(beats)
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, cap is {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"line is {len(line.split())} words, cap is {MAX_WORDS}")
    return line


def write_entry(line):
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


def main():
    line = build_line()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
