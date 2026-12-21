#!/usr/bin/env python3
"""Write the cat's one-line excuse to the entry output file.

The entry is a single sentence (1-280 characters) written to
``OUTPUT_PATH`` (default ``/output/entry.txt``) followed by one newline.
Validation runs before writing so a malformed line fails loudly instead
of producing a broken entry file.
"""

import os
from pathlib import Path

LINE = (
    "Your mug was in my sunbeam, so I filed an eviction with one paw "
    "and gravity served the papers all over your rug."
)


def validate(line: str) -> None:
    """Raise AssertionError unless ``line`` is a clean single line."""
    assert 1 <= len(line) <= 280, f"line must be 1-280 characters, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "\t" not in line, "line must not contain tab characters"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "  " not in line, "line must not contain double spaces"


def main() -> None:
    validate(LINE)

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
