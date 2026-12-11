#!/usr/bin/env python3
"""The Moon's Review of Earth entry program for make.fun.

Version 5, dark side: Earth stares at the Moon through
telescopes and calls it romance; the Moon stares back and
reports on Earth's own dark side. The concrete observation
is the mutual staring the brief names, and the comment
sections close gives the returned gaze its modern sting:
the Moon has read the replies, all of them.
"""

LINE = (
    "You stare at me through telescopes and call it romance. "
    "I have seen your dark side too. "
    "Yours has comment sections."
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
