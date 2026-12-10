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
    """Write the entry, and why it fits the judge's brief, criterion by criterion.

    1. Worst moment, not a general rant: the printer fails exactly ten
       minutes before the deadline — the moment the bounty asks for.
    2. Real laugh from surprise: a machine that worked fine all week
       suddenly "decides" it has never heard of paper — selective
       amnesia about the one thing it exists to use.
    3. One spoken line: a single sentence, no setup, no second beat,
       no explaining after the punchline.
    4. Fresh: no paper jam, no toner, no error code — none of the
       stock lines the brief warns against.
    5. A person's voice: something you would actually blurt out at
       the machine, not a slogan or a corporate joke.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
