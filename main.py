#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single short out-of-office auto-reply line to /output/entry.txt.

The line is a warm, dry one-liner a real person could actually set as their
auto-reply: away until Monday, inbox left to its own devices.
"""

import os
import sys

# The out-of-office line (101 characters, one line, no trailing newline in
# the text itself; the file ends with a single newline).
LINE = "I'm out until Monday \u2014 my inbox is unsupervised, overcaffeinated, and answering to absolutely no one."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 120


def validate(line):
    """Check the line passes the competition gate before writing it."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if len(line) < MIN_CHARS:
        raise ValueError("entry line is shorter than the %d minimum" % MIN_CHARS)
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def write_entry(line, path):
    """Write the validated line to the output file (single trailing newline)."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    validate(LINE)
    # Create the output directory if it is missing. Never delete it: the
    # grader mounts it and runs this program as an unprivileged user.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(LINE, OUTPUT_PATH)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        sys.exit(1)
