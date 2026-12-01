#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's final line at 1% battery.

Writes a single one-liner (1-200 characters) to /output/entry.txt.
"""

import os

LAST_WORDS = "Confession: I've been at 1% for an hour. I wasn't dying. I just wanted to watch you panic."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = LAST_WORDS.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
