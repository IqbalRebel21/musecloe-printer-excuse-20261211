#!/usr/bin/env python3
"""The Printer Excuse Open — one line, the funniest excuse for why the
printer never works exactly when you need it most.

The excuse: the printer was fine all week, then — ten minutes before
the deadline — decided it had never heard of paper. One spoken line,
no setup, no second beat, no explaining after the punchline. Fresh:
no paper jam, no toner, no error code. The worst possible moment is
the deadline itself, and the laugh turns on the printer's sudden,
selective amnesia about the one thing it exists to use.

Writes the excuse to /output/entry.txt, exactly as-is, no trailing
newline. The line must stay within the 1-160 character gate.
"""

import os

LINE = "It printed everything fine all week, then waited until my deadline was ten minutes away to decide it had never heard of paper."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
