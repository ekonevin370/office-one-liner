#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun bounty entry.

Writes one short joke about office life to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt if unset).
Gate: entry must be UTF-8 text of 1 to 280 characters.
"""

import os
import sys

ENTRY = (
    "Our manager said the 4pm meeting would be quick, so I brought my "
    "charger, my dinner, and a pillow — the pillow was the only thing "
    "I didn't need."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
