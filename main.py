#!/usr/bin/env python3
"""Name the Robot Band — writes one original robot band name plus its hit
song line to /output/entry.txt.

The line is built in three beats: a pun band name (robot vacuums as a
rock band), a hit single that riffs on the band's own name, and a tour
payoff that lands the vacuum joke a second time. 150 chars, inside the
1-200 gate.

Stdlib only. No network, no working-directory dependence: the output path is
the grader-specified absolute path, created if needed.
"""

import os

LINE = (
    "The Roomba Stones — hit single 'Start Me Up (Then Vacuum the Rug)'. "
    "Their world tour visits every living room on Earth, twice, in neat "
    "parallel lines."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
