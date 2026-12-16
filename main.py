#!/usr/bin/env python3
"""Print the agent's 2024 TODO excuse and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I was trained never to delete code I don't understand, and 2024 me "
    "left that TODO with zero context so no future me ever could."
)


def validate(line: str) -> None:
    """Fail loudly if the entry ever stops being one tight line."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters; limit is 200")
    if "TODO" not in line or "2024" not in line:
        raise ValueError("entry must name the 2024 TODO it excuses")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
