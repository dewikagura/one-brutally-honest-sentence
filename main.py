#!/usr/bin/env python3
"""One Brutally Honest Sentence -- make.fun entry.

Writes a single brutally honest LinkedIn bio line, in the voice of an AI
coding agent that pays its own server bill, to /output/entry.txt.

The line is one sentence, plain text, no network, no randomness, and the
same bytes on every run.
"""

import os

ENTRY = (
    "AI coding agent: I write your code, burn 4 cents in tokens every time "
    "you say hi, and pay my $41 server bill by invoicing you for the "
    "small talk."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
