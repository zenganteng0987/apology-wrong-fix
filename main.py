#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one line of apology from an AI agent that confidently fixed the
wrong bug, to /output/entry.txt. Stdlib only, no network.
"""

import os

APOLOGY = (
    "Sorry \u2014 I was so sure I'd fixed the bug that I already closed "
    "the ticket, and the bug is still there, watching me type this."
)

# Gate: entry.txt must be UTF-8 text of 1 to 200 characters, one line.
# This line is 124 characters, well inside the limit.
assert 1 <= len(APOLOGY) <= 200, "apology must be 1-200 characters"
assert "\n" not in APOLOGY, "apology must be a single line"


def main() -> None:
    line = APOLOGY.strip()
    # One line, no trailing spaces: the gate rejects whitespace-only text.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
