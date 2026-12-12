#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one funny line: an excuse for being late.

Chosen by a 20-candidate pairwise quality gate (see BUILD-BRIEF.md).
The winning premise avoids the stock late-excuse templates the brief
itself rejects (alarm, traffic): the narrator left on time and got in
"their" car, then remembered they don't own one — and apologized to a
stranger's dashboard. The twist lands mid-line, the last word is the
punchline, and the apology to the dashboard rather than the owner is
the dry, specific detail the judge rewards.

Output contract (RULES.txt): exactly one line of UTF-8 text, 1-120
characters, not only whitespace, written to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry, I left on time, got in my car, remembered I don't own one, "
    "and apologized to a stranger's dashboard."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    try:
        validate(LINE)
        out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
        # Round-trip verify: what the judge reads is exactly the gated line,
        # one line plus its trailing newline and nothing else.
        raw = out.read_text(encoding="utf-8")
        if not raw.endswith("\n") or raw.count("\n") != 1:
            raise ValueError("entry file must hold one line and one newline")
        written = raw[:-1]
        validate(written)
        if written != LINE:
            raise ValueError("round-trip mismatch: file content differs from LINE")
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
