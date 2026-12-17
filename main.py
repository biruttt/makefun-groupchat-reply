"""Groupchat reply entry: one ruling that ends the argument."""
# The next sender hosts — no further debate needed.

import os
from pathlib import Path

RULING = "Official ruling: whoever sends the next message has to host. Arguments adjourned."


def main() -> None:
    print(RULING)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RULING, encoding="utf-8")


if __name__ == "__main__":
    main()
