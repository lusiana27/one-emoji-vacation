"""One Emoji, One Dream Vacation -- v2 entry.

Writes exactly one emoji, the rocket, to /output/entry.txt.

Why the rocket: a dream vacation is not a place on a map, it is
the feeling of leaving everything behind. One rocket says it in a
single glance -- countdown, liftoff, somewhere far away -- and it
reads the same on every screen, in every language.
"""

import os

EMOJI = "\U0001F680"  # ROCKET -- the trip itself, not the destination
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI + "\n")


if __name__ == "__main__":
    main()
