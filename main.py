"""Explain your job to grandma in one line."""
from pathlib import Path

LINE = "Grandma, I keep other people's photo albums in a warehouse I can't point to, and fix it when it rains inside."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
