#!/usr/bin/env python3
"""The Printer Excuse Open -- writes one excuse line to /output/entry.txt.

Pure Python stdlib. Deterministic: the same line, byte for byte, every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Mirror the sealed gate: 1-160 chars, not only whitespace."""
    if not 1 <= len(line) <= 160:
        raise ValueError("excuse must be 1-160 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")
    return line


def build_excuse():
    """Compose the single excuse line from its two halves."""
    subject = "The printer saw the deadline"
    punchline = "filed for early retirement"
    return "%s and %s." % (subject, punchline)


def main():
    line = validate(build_excuse())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print("wrote %d bytes to %s" % (len(line.encode("utf-8")) + 1, OUTPUT_PATH))


if __name__ == "__main__":
    main()
