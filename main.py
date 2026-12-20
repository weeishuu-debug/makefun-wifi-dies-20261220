#!/usr/bin/env python3
"""One-line entry for the make.fun bounty u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.

Writes the entry to /output/entry.txt, creating the directory if needed.
"""

import os

ENTRY = (
    "When the Wi-Fi dies, we gather around the router like a campfire and tell stories about the videos we were about to watch."
)
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
