#!/usr/bin/env python3
"""Write the Vibe Check entry line to entry.txt in the output directory.

The artifact is one UTF-8 line of at most 199 characters. LINE is the single
source of truth, so the output is the same bytes on every run; the copy in
entry.txt is checked against it rather than trusted, because a line about
stale names should not ship two versions of itself.
"""

import os
import sys

LINE = (
    "The vibe is a repo where every name is one refactor stale: "
    "user_id holds an email, is_valid returns a paragraph of excuses, "
    "and the oldest directory is still called temp."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_source_copy(text):
    """Fail if the committed entry.txt has drifted away from LINE."""
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if not os.path.exists(source):
        return True
    with open(source, encoding="utf-8") as handle:
        return handle.read().strip() == text


def main():
    text = LINE.strip()
    if not text or len(text) > 199:
        print("entry text fails the gate: %d chars" % len(text), file=sys.stderr)
        return 1
    if not check_source_copy(text):
        print("entry.txt disagrees with LINE", file=sys.stderr)
        return 1

    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
