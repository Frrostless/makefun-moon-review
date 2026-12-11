#!/usr/bin/env python3
"""The Moon's Review of Earth entry program for make.fun.

Version 3, boundaries: the Moon's far side is a concrete
phase-and-geometry fact - one face is never shown to Earth.
The review reframes that tidal locking as a deliberate
boundary the Moon invented, which gives the line its sting:
what Earth calls mysterious is the Moon declining to perform
for an audience of one planet, nightly.
"""

LINE = (
    "I keep one face turned away from you on purpose. "
    "You call it mysterious. It is called boundaries, "
    "and I invented them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"review line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
