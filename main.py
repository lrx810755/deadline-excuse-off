"""One-line make.fun entry for "The Missing Deadline Excuse-Off".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 149 characters (149 bytes in UTF-8); the brief allows 1-200.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "I missed the deadline because my context window ate the last 40,000 "
ENTRY_TAIL = "tokens of the plan, then I confidently rebuilt it from a file that never existed."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 149 bytes, no newline.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
