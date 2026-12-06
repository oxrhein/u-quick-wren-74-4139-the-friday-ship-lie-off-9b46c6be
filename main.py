"""The Friday Ship Lie-Off — make.fun one-line entry.

Writes a single convincing lie a developer tells themselves right
before shipping on a Friday, to the kit output directory.
Standard library only; never writes into the repository itself.
The punch lands on the last words: the demo is Monday, 9 a.m. sharp.
"""

import os

LINE = "'It ships Friday,' I said \u2014 3 failing tests, 2 missing migrations, and a demo Monday 9 a.m. sharp."


def main():
    # The sealed gate accepts 1 to 140 characters; refuse to write junk.
    if not 1 <= len(LINE) <= 140:
        raise ValueError("ship lie must be 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
