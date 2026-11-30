#!/usr/bin/env python3
"""Fortune in One Breath — one line of fortune-cookie wisdom for 2026.

Writes a single sentence to /output/entry.txt (1-80 chars, per the gate).
Standard library only.
"""

import os
from pathlib import Path

FORTUNE = "Every scroll promises a future; only your next kind act builds one."


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-80 UTF-8 chars, one sentence.
    assert 1 <= len(FORTUNE) <= 80, f"fortune is {len(FORTUNE)} chars"
    assert FORTUNE.count(".") == 1 and FORTUNE.endswith("."), "must be one sentence"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORTUNE, encoding="utf-8")


if __name__ == "__main__":
    main()
