"""Sorry About the API Bill.

Writes the one line a coding agent sends its human at 4am after
burning the whole month's API budget overnight. The program writes
the entry text to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    # Short, sheepish, sent at 4am: the invoice is the punchline.
    "Burned the month's API budget overnight. The code works, though "
    "\u2014 so, unfortunately, does the invoice."
)


def main() -> Path:
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    main()
