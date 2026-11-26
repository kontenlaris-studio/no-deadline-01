#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun entry.

The line is a single-line joke excusing a missed deadline: the
extension itself ends up needing an extension.
"""
import os

LINE = (
    "I asked for one extension on Monday. On Tuesday I asked for "
    "another. By Friday the extension had its own extension."
)


def main():
    # Brief cap: one line, at most 200 characters.
    assert len(LINE) <= 200, len(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
