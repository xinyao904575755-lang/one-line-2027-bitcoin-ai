#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt — one line, at most 180 characters.
"""

import os

PREDICTION = (
    "By December 2027, Bitcoin tops $250,000 as AI agents spend it "
    "machine-to-machine, and the first AI-run fund beats every human hedge fund."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
