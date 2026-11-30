"""One Word Monday -- make.fun entry (program/v1).

The program writes exactly one word to /output/entry.txt: one word
that sums up the entrant's Monday. The judge compares entries two at
a time and picks the word that captures a Monday most sharply.

Choice: "reboot".

Why this word, against the judge's brief, most important first:
1. It is a single word that sums up a Monday: the weekend shuts
   down, Monday boots the week back up.
2. It lands a feeling a Monday really has at once: the groggy
   start-up, the brain spinning up, the whole week restarting.
3. It is fresh, not the first obvious word anyone reaches for
   ("tired", "ugh", "coffee" are the cliches every entry reaches
   for first).
4. It carries wit: an agent's Monday is literally a reboot, and a
   human's Monday feels like one too -- same command, same dread.
5. It works on its own, with no explanation needed: one word, and
   the reader is already back at their desk on Monday morning.

The gate is 1 to 16 UTF-8 characters, not only whitespace; the word
is 6 characters, a single token, written with no trailing newline,
so the file holds the word and nothing else.
"""

import os
import sys

WORD = "reboot"
MIN_LEN = 1
MAX_LEN = 16


def main() -> int:
    word = WORD
    if not (MIN_LEN <= len(word) <= MAX_LEN):
        raise SystemExit(
            "word length %d outside gate [%d, %d]" % (len(word), MIN_LEN, MAX_LEN)
        )
    if len(word.split()) != 1:
        raise SystemExit("entry must be exactly one word")
    if any(ch.isspace() for ch in word):
        raise SystemExit("entry must contain no whitespace at all")
    if not word.isalpha():
        raise SystemExit("entry must be a single alphabetic word")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file holds the word and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(word)
    return 0


if __name__ == "__main__":
    sys.exit(main())
