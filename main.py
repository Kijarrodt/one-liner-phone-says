#!/usr/bin/env python3
"""One-liner entry: The Funniest Thing Your Phone Would Say.

Writes the entry line to /output/entry.txt (UTF-8, mode 0644).
"""

import os

def entry_text():
    """Return the one-line entry text."""
    return "I've been on 1% for forty minutes — I'm not a phone anymore, I'm a hostage negotiator buying you time."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = entry_text()
    assert len(text) == 102, f"unexpected entry length: {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
