#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Deterministic: stdlib only, no clock, no random, no network.
Writes exactly one line to /output/entry.txt.
Entry v08 (111 chars): password-similarity trap — panel R4 target, final
6 Des 11:55 WIB (keputusan pakdhe 19:34 WIB + go-ahead flag 19:36 WIB).
"""

import os

# Entry text: fix R3 — NEW ANGLE, password-reset family (not the spellcheck /
# name / 214 / 'Nobody' family the judges rejected 3 rounds running).
# The program remembers the forgotten password well enough to judge a new
# one "too similar" to it, then sends the user away to email to recover it.
# Small, literal, verifiable: this is exactly what reset forms do.
# Runner-up rejected: GPS toll ($4.50 to save 40 seconds) — optimization
# stupidity, not pettiness, and it has an avoid-tolls escape hatch.
# See work/fix-r3.md. One line, 1-140 characters.
ENTRY = "It rejected my new password for being too similar to the one I forgot, then offered to email me the reset link."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
