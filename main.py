"""The Funniest One-Line Excuse for Being Late - entry program.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "I was halfway through folding a fitted sheet, "
    "and I refuse to surrender to a fitted sheet."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def check_line(line):
    assert 1 <= len(line) <= 120, "entry must be 1-120 characters"
    assert "\n" not in line, "entry must be exactly one line"
    return line


def main():
    check_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
