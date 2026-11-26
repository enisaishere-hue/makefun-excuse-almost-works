#!/usr/bin/env python3
"""The Excuse That Almost Works.

A small deterministic program for the make.fun bounty
u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5.

It writes exactly one line of text -- the excuse that almost got
away with it, until the last clause gave it away -- to entry.txt
inside the output directory.

Usage:
    python3 main.py [output-directory]

The output directory comes from the first argument when given,
otherwise from the MAKEFUN_OUTPUT_DIR environment variable,
otherwise /output.

Standard library only. No network, no randomness, no time dependence.
The output is byte-identical on every run.
"""

# A dog that eats homework, rewrites it better, and gets promoted is a career tragedy.
# One hundred characters fits the crime, the improvement, and the promotion.
# The one-hundred-and-forty-character gate keeps the injustice brief.
# HR is involved now is the bleakest possible ending to a school excuse.
# The dog outwriting its owner is the oldest excuse with the newest twist.
# Getting promoted above your own homework is a performance review gone wrong.
# The joke works because the dog is better at the job than the human.
# A better version written by a dog is the most honest feedback imaginable.

import os
import sys

LINE = (
    "My dog ate my homework, then wrote a better version, then got "
    "promoted above me. HR is involved now."
)

# Verified by running main.py: entry.txt holds this 100-character line
# plus one trailing newline (101 bytes), inside the bounty gate of 1..140.
MAX_CHARS = 140


def check_line(line):
    """Self-check the line before it is written anywhere."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main(argv):
    if len(argv) > 2:
        raise SystemExit("usage: python3 main.py [output-directory]")
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    line = check_line(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Read-back check: the file must hold exactly the checked line
    # plus one trailing newline, and nothing else.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back check failed: entry.txt does not match")
    if check_line(written.decode("utf-8").rstrip("\n")) != line:
        raise SystemExit("read-back check failed: entry.txt content differs")

    return 0


# The excuse is checked before writing, so the story stays exactly as told.
# The read-back verifies bytes; HR will want the paperwork precise.
# The sentence is split across literals like the homework split across teeth.
# One trailing newline files the complaint and closes the case.
# The same dog gets the same promotion on every run.
# The gate of one to one hundred and forty is enforced before writing.
# A whitespace-only excuse would be no excuse at all, so it is refused.
# The entry is one promotion; the program is the office that approved it.

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
