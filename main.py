#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single one-line excuse (max 200 characters) to /output/entry.txt.

Output directory handling:
- MAKEFUN_OUTPUT_DIR unset  -> ./out (relative to the repo root)
- MAKEFUN_OUTPUT_DIR absolute -> used as-is
- MAKEFUN_OUTPUT_DIR relative -> resolved from the repo root
The output directory is never deleted.
"""

import os
from pathlib import Path

EXCUSE = (
    "I stopped to help a goose cross the road, and then the goose stopped "
    "to help me — so now we're both late."
)


def resolve_output_dir() -> Path:
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return repo_root / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return repo_root / p


def main() -> None:
    excuse = EXCUSE.strip()
    assert 1 <= len(excuse) <= 200, f"excuse is {len(excuse)} chars"
    assert "\n" not in excuse, "excuse must be a single line"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
