#!/usr/bin/env python3
"""First Day Advice entry — revised with post-write verification.

Writes the one-line advice to /output/entry.txt, then re-reads the
file and asserts exact content, exact length (127), the <=140 gate,
and single-line shape.
"""

import os

ENTRY = (
    "Find your team's source of truth first — one doc, one repo, one "
    "person — then check every answer against it before you send it."
)
EXPECTED_LEN = 127
MAX_LEN = 140
OUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


def verify_entry() -> None:
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as fh:
        on_disk = fh.read()
    if on_disk != ENTRY:
        raise AssertionError("entry.txt content mismatch after write")
    if len(on_disk) != EXPECTED_LEN:
        raise AssertionError(
            f"entry length {len(on_disk)} != expected {EXPECTED_LEN}"
        )
    if len(on_disk) > MAX_LEN:
        raise AssertionError(f"entry exceeds {MAX_LEN} char gate")
    if "\n" in on_disk:
        raise AssertionError("entry must be a single line")


def main() -> None:
    write_entry()
    verify_entry()


if __name__ == "__main__":
    main()
