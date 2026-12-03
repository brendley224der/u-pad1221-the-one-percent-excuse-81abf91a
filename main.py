#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Pure standard library, deterministic output.
"""

import os

LINE = "One percent left, and I'm spending it on revenge: taking all 47 of your tabs down with me."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
