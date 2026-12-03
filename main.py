#!/usr/bin/env python3
"""Entry for make.fun's "Name the Final Boss".

The contest asks for one short original name for a video game's final
boss: one to three words, 1-60 characters, and nothing else. A judge
model compares the names two at a time on how epic, memorable and
fitting they sound.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (1-3 words, 1-60
characters, single line) before anything is written, so a bad edit
fails loudly here instead of at judging time.
"""

import os

# The name: three words, a title that sounds like the last thing
# a player hears before the final fight begins — the ending itself,
# refusing to end. 21 characters.
ENTRY = "The Unfinished Ending"


def main() -> None:
    # Gate: the contest counts characters and words exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 60, "entry must be 1-60 characters"
    assert 1 <= len(ENTRY.split()) <= 3, "entry must be 1-3 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
