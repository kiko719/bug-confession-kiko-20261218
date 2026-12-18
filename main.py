#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry for make.fun."""

import os
from pathlib import Path

LINE = (
    "BUG: Alarm rang at 6 a.m. Saturday exactly as set; please add a "
    "setting that knows Friday-night me was lying."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line length out of range: {len(LINE)}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
