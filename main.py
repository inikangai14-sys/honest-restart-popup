#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line (1-199 chars, no trailing newline) to entry.txt.

Stdlib only. Reads nothing from the input directory: this bounty has no
input data. Honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR, falling back
to /input and /output.
"""

import os
from pathlib import Path

LINE = (
    "Restart required: your laptop is fine \u2014 it's your career that "
    "needs restarting. Your pitch deck dies in 10 minutes, client already "
    "on Zoom. [Restart]"
)


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    _ = input_dir  # No input data for this bounty.
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 199, f"entry length {len(LINE)} out of range"
    with open(output_dir / "entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
