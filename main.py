#!/usr/bin/env python3
"""Write one Yelp-style line from a pack of instant noodles to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os

ENTRY = (
    "1 star. Dani kept me for an earthquake. He ate me at 2:11 a.m. "
    "because the Wi-Fi died for nine minutes. Civilization held. Dani didn't."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the entry is empty or over the 199-character limit."""
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) > 199:
        raise ValueError(
            f"entry text is {len(text)} characters; limit is 199 characters"
        )


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    # Write exactly one UTF-8 line: the entry plus a single trailing newline,
    # so the output is consistent regardless of how ENTRY was defined.
    payload = ENTRY.rstrip("\n") + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
