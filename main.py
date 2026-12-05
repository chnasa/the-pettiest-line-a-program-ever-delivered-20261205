#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Deterministic: stdlib only, no clock, no random, no network.
Writes exactly one line to /output/entry.txt.
"""

import os

# Entry text: chosen by pairwise tournament of 16 variants
# (see tournament/report.md). One line, 1-140 characters.
ENTRY = "My banking app texted a 6-digit code, expired it after 29 seconds, then asked me to type in the code it had just killed to prove it was me."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
