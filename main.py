"""One star: the planner's first entry is the planner.

A one-line review of the writer's own 2026: the save-money resolution
is broken by the very planner bought to keep it, and the planner's
first ledger entry records its own $40 cost.
"""

import os
from pathlib import Path

# The turn: buying the planner breaks the resolution, and its first
# entry documenting that break is the punchline, in one breath.
LINE = (
    "One star: my 2026 resolution was 'save money' — I bought a $40 "
    "planner, and its first entry was 'planner: $40.'"
)
CAP = 200


def destination() -> Path:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def review(line: str) -> str:
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"review runs {len(line)} characters, cap is {CAP}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("review must arrive as a single unpadded line")
    return line


def main() -> None:
    destination().write_text(review(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
