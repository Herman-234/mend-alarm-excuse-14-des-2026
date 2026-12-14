#!/usr/bin/env python3
"""Write the winning one-line alarm-clock excuse to entry.txt.

Gate: UTF-8 text, 1-200 characters, one line, not only white space.
Output dir: $MAKEFUN_OUTPUT_DIR, else /output, else ./output.
"""

import os
from pathlib import Path

LINE = (
    "I screamed at 7:00, you backhanded me into the laundry, and from "
    "inside a damp gym sock I made an executive decision: we're both "
    "calling in sick."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    # Only use /output when it exists AND is writable; on a dev machine it
    # may exist but belong to root, which would crash the local test run.
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "entry must not be only white space"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {out / 'entry.txt'} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
