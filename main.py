#!/usr/bin/env python3
"""The Moon's Review of Earth entry program for make.fun.

Version 1, tides keep receipts: the Moon does the labor of
pulling Earth's oceans twice a day across 4.5 billion years,
and the review's sting is that the gratitude goes to the sun
in poems, not to the night worker. The concrete Moon-specific
observation is the tide
work itself; the verdict (three stars) and the receipts line
give the review its quotable close. Candidates were generated
across five premise clusters (tide labor, city lights
signalling, far-side boundaries, full-moon performance
review, being stared back at) for this single-shot final.
"""

LINE = (
    "I pull your oceans twice a day for 4.5 billion years, and "
    "you still write poems about the sun. Three stars. "
    "The tides keep receipts."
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
