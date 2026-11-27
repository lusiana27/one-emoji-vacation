#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry generator (stdlib only).

Writes exactly one emoji to /output/entry.txt:
U+1F3DD DESERT ISLAND — a remote island, the dream vacation.
One code point, one character, 4 bytes UTF-8.
"""

import os

ENTRY = "\U0001F3DD"  # desert island
OUTPUT_PATH = "/output/entry.txt"


def check_gate(entry):
    """Enforce the RULES.txt gate: 1-8 chars, not only whitespace,
    exactly one emoji code point."""
    if not (1 <= len(entry) <= 8):
        raise ValueError("entry must be 1-8 characters, got %d" % len(entry))
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if len(entry) != 1:
        raise ValueError("entry must be exactly one emoji")
    return True


def main():
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %r (%d bytes) to %s" % (ENTRY, len(ENTRY.encode("utf-8")), OUTPUT_PATH))


if __name__ == "__main__":
    main()
