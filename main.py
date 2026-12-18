#!/usr/bin/env python3
"""Your pillow texts you at midnight.

One hundred forty characters, ending with a
period. A pillow knows the 3 AM worries, the
cold-side flipping, the same anxiety monologue
nightly. It sounds like a tired partner who
has finally replied to the draft it has heard
fourteen times, and it was fine at draft two.
"""

import os

LIMIT = 140  # gate cap for this bounty
MESSAGE = (
    "We need to talk about the 3 AM worry monologues;",
    "I have heard the email draft fourteen times",
    "and it was fine at draft two.",
)


def text():
    line = " ".join(MESSAGE)
    assert len(line) <= LIMIT
    assert line.endswith(".")
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
