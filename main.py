#!/usr/bin/env python3
"""Write the one-line entry for the pajamas excuse competition."""

import os

ENTRY = (
    "At 7:12 a.m. I took the trash out in these, waved at my neighbor, "
    "and got waved back \u2014 legally, they're street clothes now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
