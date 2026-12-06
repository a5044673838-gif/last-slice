#!/usr/bin/env python3
"""last-slice: write one line, in the voice of the last slice of pizza
nobody took, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only. The line is a single line of 1-140 characters.
"""

import os
import sys

LINE = (
    "Everyone was too polite to take the last slice, so here I sit "
    "under the fridge light, the only slice ever rejected by good manners."
)


def main() -> int:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly LINE with no trailing newline, so the gate counts
    # precisely len(LINE) characters (131) and nothing extra.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    print(f"wrote {path}: {len(LINE)} characters")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
