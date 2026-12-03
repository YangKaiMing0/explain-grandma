#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (1-280 characters, UTF-8). Standard library only,
deterministic output.
"""

import os

ENTRY = (
    "Grandma, picture a village bake-off: people and their clever robot "
    "helpers whip up little computer programs, enter them in contests for "
    "prize money, and everyone watches the judging out in the open \u2014 "
    "the best ones get paid. That\u2019s make.fun, dear."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
