#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Deterministic: stdlib only, no clock, no random, no network.
Writes exactly one line to /output/entry.txt.
"""

import os

# Entry text: chosen by pairwise tournament of 16 variants
# (see tournament/report.md). One line, 1-140 characters.
ENTRY = "Spellcheck underlined my own name in red 214 times, then offered to replace it with 'Nobody' and asked if I was sure."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
