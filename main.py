#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — one-line entry.

A disappointed alien tourist files its one-star review of planet
Earth: a nine-light-year flight, only to queue for water and be
charged for the bag to carry it in. The program writes that review
to /output/entry.txt, exactly as the gate expects: UTF-8 text, 1 to
250 characters, no trailing newline, so the file is byte for byte the
review itself.
"""

import argparse
import os
import sys

LINE = "Flew nine light-years for a holiday and the locals made me queue to buy water, then charged me for the bag to carry it in. One star: the sunsets are lovely, the species is not."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 250


def validate(text):
    """The gate only accepts 1-250 characters of real text, at most two sentences."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text.count(".") > 2:
        raise ValueError("review must be at most two sentences")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the review byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the review itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the review byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the alien's one-star review to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the review (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
