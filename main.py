#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Deterministic: stdlib only, no clock, no random, no network.
Writes exactly one line to /output/entry.txt.
"""

import os

# Entry text: fix R1 winner v07r4 — beat v07 head-to-head 2-0 (Groq, both directions);
# replaces tournament champion v07 (see work/fix-r1.md). One line, 1-140 characters.
ENTRY = "Spellcheck underlined my name 214 times, then autocompleted my resignation letter with 'Nobody' and sent it before I could stop it."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
