"""One star: the planner's first entry is the planner."""

import os
from pathlib import Path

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
