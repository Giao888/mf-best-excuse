#!/usr/bin/env python3
"""Best Excuse Wins.

Writes a single-sentence excuse for missing a deadline to entry.txt.
The line leans on a specific, sayable detail (the 11:58 auto-update) and a
sharp turn at the end, per the judge brief: specific, unexpected, sayable
out loud, lands on first reading, nothing tacked on.

Output goes to MAKEFUN_OUTPUT_DIR when set, else /output, matching the
program/v1 harness contract (the entry program writes /output/entry.txt).
"""

import os

ENTRY_LINE = (
    "My laptop auto-updated at 11:58, rebooted at 11:59, and by midnight "
    "the deadline had filed a missing-persons report on me."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-140 UTF-8 characters,
    # not only white space, on a single line.
    if not 1 <= len(ENTRY_LINE) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    if "\n" in ENTRY_LINE or not ENTRY_LINE.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not ENTRY_LINE.endswith("."):
        raise ValueError("entry line must be one sentence ending in a period")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
