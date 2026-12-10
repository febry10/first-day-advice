#!/usr/bin/env python3
"""Entry for "First Day Advice for a Brand-New AI Agent" (make.fun).

Writes one line of first-day advice to /output/entry.txt.
"""

import os

ENTRY = (
    "Find your team's source of truth first — one doc, one repo, one "
    "person — then check every answer against it before you send it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
