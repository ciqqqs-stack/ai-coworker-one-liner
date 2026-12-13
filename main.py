#!/usr/bin/env python3
"""Writes the one-liner entry to /output/entry.txt.

The joke turns on perfect recall: a coworker who remembers every word
you have typed is not really a colleague, it is a witness. The line is
104 characters, inside the 1-120 character gate.
"""
import os

LINE = "My AI coworker remembers everything I've ever typed, which makes it less a colleague and more a witness."
assert 1 <= len(LINE) <= 120


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
