#!/usr/bin/env python3
"""Drop one deadpan ruling into the output file and stop.

The joke works because it turns the urge to get the last word into a
liability: whoever cannot resist replying next volunteers to host.
"""

import os
from pathlib import Path

RULING = (
    "Official ruling: whoever sends the next message has to host. "
    "Arguments adjourned."
)


def choose_destination() -> Path:
    """Pick the output path from the environment, grader-style first."""
    explicit_path = os.environ.get("OUTPUT_PATH", "").strip()
    if explicit_path:
        return Path(explicit_path)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def main() -> None:
    destination = choose_destination()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Deliberately no trailing newline: the ruling stands on its own.
    destination.write_text(RULING, encoding="utf-8")


if __name__ == "__main__":
    main()
