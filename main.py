"""Entry for The Funniest Three-Word Production Outage Alert.

Competition slug:
    u-kilnforge-auto-the-funniest-three-word-production-793ef318

The program writes exactly one line to /output/entry.txt. The line is a
three-word production outage alert followed by a short parenthetical
that delivers the punchline. It is validated before anything is
written, so a malformed edit fails loudly instead of submitting a
broken entry.
"""

import os
import sys

LINE = "Backups Were Theoretical (nobody tested restore)"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def validate(line):
    """Check that ``line`` satisfies every rule of the bounty.

    Rules: the value is a string, it is a single line with no newline
    characters, its length is between 1 and 140 characters, it has
    exactly three words before the opening parenthesis, and it carries
    a non-empty parenthetical after those three words.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    if "(" not in line or not line.rstrip().endswith(")"):
        raise ValueError("entry must end with a parenthetical")
    head, _, tail = line.partition("(")
    words = head.split()
    if len(words) != 3:
        raise ValueError(
            "entry needs exactly three words before the parenthesis, "
            "got %d" % len(words)
        )
    if not tail[:-1].strip():
        raise ValueError(
            "parenthetical must carry the punchline, not be empty"
        )
    return line


def main():
    """Validate the line and write it to /output/entry.txt."""
    line = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
