#!/usr/bin/env python3
"""Outage Alert: a three-word production status."""

import os
from pathlib import Path

ENTRY = "Production is napping."


def main() -> None:
    """Print the alert and save it for the grader."""
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
