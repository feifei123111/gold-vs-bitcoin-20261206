#!/usr/bin/env python3
"""Entry writer for Gold or Bitcoin: One Line, One Year Out.

The program writes one committed one-year call to entry.txt inside
the directory named by MAKEFUN_OUTPUT_DIR (default /output). It uses
only the Python standard library and always writes the same bytes.

The pick is gold. The reasoning rests on two concrete facts: central
banks keep buying record tonnage, a durable bid no single event can
switch off, and gold never falls 15% in a week, which is exactly what
a store of value has to survive. The closing contrast — the boring
rock against the leveraged chip — says in one image why the metal
holds value better over a year.

Context at writing, 2026-12-06: Bitcoin fell below $50,000 on Dec 4
and trades near $43,200, down 4.4% in 24 hours. 138 characters, one
line, inside the 1-140 gate.
"""

import os

ENTRY = "Gold. Central banks keep buying record tonnage, and gold never falls 15% in a week \u2014 a year out, the boring rock beats the leveraged chip."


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
