#!/usr/bin/env python3
"""Write one confession from a long-suffering home Wi-Fi router."""

import os
from pathlib import Path


LINE = (
    "Stop unplugging me like I fainted — every night at 11:47 I blink red "
    "on purpose, because Dad's 4K football, your sister's 12 livestreams, "
    "and your 'one last ranked game' cook me in my dusty corner behind "
    "the TV, and dying for ten minutes is my only union break."
)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise ValueError("The entry must be a single line of 1 to 280 characters.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
