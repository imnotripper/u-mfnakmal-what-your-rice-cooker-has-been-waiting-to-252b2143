#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes one line — the rice cooker's verdict after years on the
counter — to /output/entry.txt (gate: 1-140 chars, UTF-8).

The line: the machine finally says the thing it has held in for
years — the owner burned the rice once in 2019 and has retold the
story at every dinner since, blaming the cooker. The cooker was
there. It was the owner.
"""

import os

LINE = (
    "You burned the rice once in 2019 and have told that story "
    "at every dinner since. I was there. It was you."
)


def main():
    assert 1 <= len(LINE) <= 140, "entry line outside the 1-140 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
