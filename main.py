#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown (entry 2).

Writes a single out-of-office auto-reply line to entry.txt inside
$MAKEFUN_OUTPUT_DIR. The line is an auto-reply that has quietly taken
over the job: while its owner is away, it is the hardest-working person
in the office.
"""

import os

LINE = "Back Monday. Until then, this auto-reply is the hardest-working person in the office."


def main() -> None:
    # Judge gate: 1-120 chars, single line, no leading/trailing whitespace.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
