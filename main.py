"""Standup Alibi Sprint entry.

Writes one excuse for missing the morning standup to entry.txt.
Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR
when the harness sets it, and falls back to ./output otherwise.
"""

import os
from pathlib import Path

ENTRY = "My excuse for missing standup got stuck in another meeting and couldn't make it either."


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    return Path(base) / "entry.txt"


def main() -> int:
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("entry fails the 1-180 character gate")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt does not match the entry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
