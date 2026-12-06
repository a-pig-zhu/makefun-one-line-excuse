#!/usr/bin/env python3
"""Entry for make.fun bounty 'One Line, One Excuse'. Prints the entry verbatim and writes it to entry.txt for the judge."""

import os
from pathlib import Path

ENTRY = "We delayed the game because the NPCs unionized and demanded weekends off, and honestly, they had a point."


def main() -> None:
    print(ENTRY)
    # The judge compares /output/entry.txt: write the entry there too (submitted 2026-12-06).
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
