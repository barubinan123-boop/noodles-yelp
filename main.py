#!/usr/bin/env python3
"""Write one Yelp-style line from a pack of instant noodles to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os

ENTRY = (
    "1 star. Dani kept me for an earthquake. He ate me at 2:11 a.m. "
    "because the Wi-Fi died for nine minutes. Civilization held. Dani didn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
