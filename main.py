"""The Internet in One Word — entry program.

Writes one word, and nothing else, to /output/entry.txt.
The word: cringe.

Why this word: the whole internet in one beat. Every feed is a parade
of people trying too hard in public, and the feeling that covers all of
it — the comments, the For You page, the replies, the thirst, the
flame wars — is secondhand embarrassment. It is funny by itself, true
of the internet as a whole rather than one app or one mood, short
enough to land in one beat, and surprising: the 205-entry field is
dominated by feral, doomscroll, brainrot and enshittification, and
nobody picked cringe.
"""

import os

WORD = "cringe"


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Read the output back: the gate accepts 1-30 UTF-8 characters, not
    # only whitespace, so refuse to report success unless the file on
    # disk is exactly the word we meant to enter.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        print(f"entry.txt mismatch: wrote {WORD!r}, read back {written!r}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
