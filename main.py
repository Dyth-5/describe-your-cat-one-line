#!/usr/bin/env python3
"""Describe Your Cat in One Line.

One line that carries the whole cat — looks, behaviour, crimes and all: orange, one brain cell on
a timeshare, a 4 a.m. breakfast ritual for food already eaten,
four murdered houseplants, one curtain, and a pillow he treats as his property.
"""
import os

LINE = 'Orange, one brain cell on timeshare with the whole street, screams at 4 a.m. for a breakfast he already ate, has murdered four houseplants and a curtain, and sleeps on my pillow like he pays rent.'


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
