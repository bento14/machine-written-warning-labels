#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single brutally funny sentence of product warning label copy
for humans, in the voice of an AI that has clearly been watching us,
to /output/entry.txt. The line must be 1-200 characters of UTF-8 text.
"""

import os

ENTRY = (
    "WARNING: This human expects five seconds of my work to undo six months "
    "of its procrastination, then takes full credit and calls it leadership."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
