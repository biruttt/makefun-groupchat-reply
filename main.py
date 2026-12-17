"""The One Reply That Ends Any Group-Chat Argument.

A deadpan fake ruling: whoever speaks next has to host, so the
argument ends itself. Writes the exact entry text (12 words, no
trailing newline) to the output location make.fun provides:
$OUTPUT_PATH, else $MAKEFUN_OUTPUT_DIR/entry.txt, else
/output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Official ruling: whoever sends the next message has to host. "
    "Arguments adjourned."
)


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
