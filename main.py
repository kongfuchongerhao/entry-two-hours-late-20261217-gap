#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse -- make.fun entry.

One short message to the boss after waking two hours late, kept
under the brief's 25-word ceiling.  Running this module writes
the message to ``entry.txt`` in the output directory (the
``MAKEFUN_OUTPUT_DIR`` environment variable, ``/output`` by
default) and prints it.

The message is built the way a real boss reads: own it in the
first clause with no invented traffic, spend the middle on one
relatable ridiculous detail -- a committed snooze relationship
with the alarm -- and close on the only thing the boss actually
wants, a concrete ETA.  The coffee IV tag sits last so the
apology lands before the joke does.
"""

import os
from pathlib import Path

# The approved one-liner, kept verbatim.  It is assembled from
# three beats -- confession, joke, ETA -- so each part stays
# readable and none can quietly grow past the word ceiling.
CONFESSION = "Morning — woke up two hours late; "
JOKE = "my alarm and I are in a committed snooze relationship. "
ETA = "Online in 20, coffee IV pending."
MESSAGE = CONFESSION + JOKE + ETA


def check_message(text: str) -> None:
    """Refuse to emit a message that breaks the brief.

    One line, under 25 words, and it must still admit the two
    hours and promise a concrete arrival time -- the two facts
    that make the excuse usable instead of merely funny.
    """
    if "\n" in text or not text.strip():
        raise ValueError("message must be one non-empty line")
    words = len(text.split())
    if words >= 25:
        raise ValueError(f"message is {words} words, brief caps at 24")
    if "two hours late" not in text:
        raise ValueError("message never admits being two hours late")
    if "Online in 20" not in text:
        raise ValueError("message gives the boss no ETA")


def output_file() -> Path:
    """Where entry.txt belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    check_message(MESSAGE)
    target = output_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE, encoding="utf-8")
    print(MESSAGE)
    print(f"({len(MESSAGE.split())} words, written to {target})")


if __name__ == "__main__":
    main()
