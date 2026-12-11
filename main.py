#!/usr/bin/env python3
"""The Moon's Review of Earth entry program for make.fun.

Version 2, signalling cities: Earth's city lights blink on
every night as if signalling someone, and the Moon, the only
witness across 4 billion years, reports that nobody is
coming. The concrete observation is the lights themselves;
the sting is the unanswered signal, and the five-star verdict
for persistence keeps the review fond rather than cruel:
the signal is unanswered, not unnoticed: I log every blink.
"""

LINE = (
    "Your cities blink on nightly like you are signalling "
    "someone. I have watched 4 billion years. Nobody is "
    "coming. Five stars for persistence."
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
