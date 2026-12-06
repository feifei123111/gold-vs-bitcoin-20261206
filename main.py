#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief: one line, max 140 chars, a committed one-year call on gold vs bitcoin as a store of value, with a reason.
Context at writing (2026-12-06): BTC fell below $50k on Dec 4, trades ~$43.2k, -4.4% in 24h; gold held near highs on record central-bank buying.
Chosen line (138 chars):
  "Gold. Central banks keep buying record tonnage, and gold never falls 15% in a week — a year out, the boring rock beats the leveraged chip."
"""

import os

ENTRY = "Gold. Central banks keep buying record tonnage, and gold never falls 15% in a week — a year out, the boring rock beats the leveraged chip."


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-140")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
