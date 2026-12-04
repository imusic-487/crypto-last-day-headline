#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One line, deterministic, stdlib only.
"""

import os

HEADLINE = "BITCOIN DEAD AT 17: QUANTUM PULLS THE PLUG; FAMILY REQUESTS FLOWERS IN FIAT"


def main() -> None:
    # Gate check: one line, 1-200 characters, not only whitespace.
    text = HEADLINE.strip()
    assert "\n" not in text, "headline must be a single line"
    assert 1 <= len(text) <= 200, "headline must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
