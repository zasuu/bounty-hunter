"""BH-05 entry writer.

Writes the final one-sentence entry to /output/entry.txt.
Python 3 standard library only (pathlib).
"""

from pathlib import Path

ENTRY = (
    "Before calling any function you did not write, "
    "grep the installed package for its exact name; "
    "if it is not there, it does not exist."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> int:
    OUTPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
