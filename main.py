#!/usr/bin/env python3
"""Write the cat's one-line excuse to the entry output file."""

import os
from pathlib import Path

LINE = (
    "Your mug was in my sunbeam, so I filed an eviction with one paw "
    "and gravity served the papers all over your rug."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
