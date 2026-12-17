#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

The line works like a mock-official ruling: it does not pick a side,
it makes speaking next carry a cost everyone wants to avoid. Whoever
types again volunteers to host, so silence suddenly wins.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Official ruling: whoever sends the next message has to host. "
    "Arguments adjourned."
)


def output_path() -> Path:
    """Resolve where the entry text belongs, in priority order."""
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def check_entry(text: str) -> None:
    """Keep the reply inside the brief: one line, at most 25 words."""
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-empty line")
    if len(text.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")


def main() -> None:
    check_entry(ENTRY_TEXT)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8, and deliberately no trailing newline.
    target.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
