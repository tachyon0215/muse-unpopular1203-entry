#!/usr/bin/env python3
"""Emit this entry's single sentence into entry.txt.

Built for the make.fun sprint "One Sentence, One Unpopular Truth".
The sentence never changes between runs: no clock, no dice, no network.
"""

import os
from pathlib import Path

# The sentence is kept as two halves, split at the semicolon, so the
# punctuation joining them is supplied by the code rather than typed twice.
FIRST_HALF = "You do not need more time"
SECOND_HALF = "you need fewer things you only agreed to because saying no felt rude."
CHAR_LIMIT = 200


def compose() -> str:
    """Join the halves and add the trailing newline the file carries."""
    return FIRST_HALF + "; " + SECOND_HALF + "\n"


def _ends_once(line: str) -> bool:
    """True when the line carries exactly one sentence-ending mark."""
    return sum(line.count(mark) for mark in ".!?") == 1


# Each rule pairs a test the bare line must pass with the complaint
# raised when it fails; guard() simply walks the table in order.
RULES = (
    (lambda line: bool(line.strip()), "the sentence is blank"),
    (lambda line: len(line) <= CHAR_LIMIT, "the sentence is over the character limit"),
    (lambda line: "\n" not in line and "\r" not in line, "the sentence spills onto a second line"),
    (_ends_once, "the payload is not a single sentence"),
)


def guard(payload: str) -> None:
    """Refuse to write anything that is not exactly one tidy sentence."""
    line = payload.rstrip("\n")
    problems = [complaint for passes, complaint in RULES if not passes(line)]
    if problems:
        raise ValueError("; ".join(problems))


def target_dir() -> Path:
    """The folder the grader expects entry.txt to land in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def run() -> None:
    payload = compose()
    guard(payload)
    folder = target_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(payload.encode("utf-8"))


if __name__ == "__main__":
    run()
