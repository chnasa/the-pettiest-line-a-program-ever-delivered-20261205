#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Deterministic: stdlib only, no clock, no random, no network.
Writes exactly one line to /output/entry.txt.
"""

import os

# Entry text: fix R2 switch to v07r3 — panel R2 (Gemini) rejected v07r4's
# auto-send dramatization as unrealistic; v07r3 keeps one small-evil
# specific action (silent replace in an already-signed contract), no send.
# See work/panel-r2.md. One line, 1-140 characters.
ENTRY = "Spellcheck underlined my name 214 times, then silently replaced it with 'Nobody' in the contract I had already signed."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
