#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Funniest One-Line Excuse for Being Late'.

Writes exactly one line of text (122 characters, UTF-8) to /output/entry.txt.
Deterministic: the same entry is written on every run.
"""

from pathlib import Path

EXCUSE_PARTS = (
    "I set three alarms, and all three held a secret meeting and voted",
    "to let me sleep in \u2014 democracy failed me, boss, I swear.",
)

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Join the excuse parts into the single entry line."""
    entry = " ".join(EXCUSE_PARTS)
    assert len(entry) <= 200, "entry exceeds the 200-character limit"
    return entry


def write_entry(path: Path, entry: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")


def main() -> None:
    write_entry(OUTPUT_PATH, build_entry())


if __name__ == "__main__":
    main()
