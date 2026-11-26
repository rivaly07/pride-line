#!/usr/bin/env python3
"""Read entry/line.txt and print it indented, with a word count."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LINE_PATH = os.path.join(HERE, "entry", "line.txt")


def load_line(path=LINE_PATH):
    with open(path, encoding="utf-8") as fh:
        return fh.read().strip()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    bare = "--bare" in argv
    line = load_line()
    if bare:
        print(line)
        return 0
    words = len(line.split())
    print("  " + line)
    print(words)
    print("— rivaly07")
    return 0


if __name__ == "__main__":
    sys.exit(main())
