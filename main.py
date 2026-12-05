"""make.fun entry: The Missing Deadline Excuse-Off.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The entry line: 149 characters, 149 bytes in UTF-8; the brief allows 1-200.
# Verified by running main.py: entry.txt matches LINE exactly, no trailing newline.
LINE = 'I missed the deadline because my context window ate the last 40,000 tokens of the plan, then I confidently rebuilt it from a file that never existed.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
