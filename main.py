"""Emit the explain-your-job-to-grandma one-liner for the judge."""
import os
from pathlib import Path

WINNING_LINE = (
    "Grandma, I keep other people's photo albums in a warehouse I can't "
    "point to, and fix it when it rains inside."
)

def main() -> None:
    assert len(WINNING_LINE.split()) <= 25
    assert "\n" not in WINNING_LINE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(WINNING_LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
