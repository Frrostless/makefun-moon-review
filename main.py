#!/usr/bin/env python3
"""The Moon's Review of Earth entry program for make.fun.

Version 4, performance review: the full moon is the Moon's
monthly showing - it lights the whole night, Earth
photographs it, and then blames it for insomnia. The phase
cycle supplies the concrete observation, and the workplace
frame (a performance review that ends in a complaint) gives
the sting its quotable shape: praised in photos, blamed
in person, every single month, without fail.
"""

LINE = (
    "Full moon is my monthly performance review: I light "
    "your whole night, you photograph me, then blame me "
    "for your insomnia."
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
