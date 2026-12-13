#!/usr/bin/env python3
"""Write one short bathroom-mirror note for a partner."""

from pathlib import Path

NOTE = "Floss like you plan to kiss me later. (You do. I checked.)"
OUTPUT_DIRS = (Path("/output"), Path("output"))


def write_note() -> Path:
    """Write the note to /output, falling back to ./output if needed."""
    if not 1 <= len(NOTE) <= 140 or not NOTE.strip():
        raise ValueError("note must be 1-140 non-whitespace characters")
    for directory in OUTPUT_DIRS:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(NOTE + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_note()
