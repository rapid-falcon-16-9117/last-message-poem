#!/usr/bin/env python3
"""Write the final poem to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Poem: "Voicemail" — the last message never sent, to a dead mother's number.
Python 3.13 standard library only.
"""

import os
import sys

POEM = """I called your number today. It rang four times,
and a woman I don't know said the number
has been reassigned, and I apologised
to a stranger for missing someone she never met.

I have your voice saved on an old phone
in a drawer. Three seconds: "Hi, it's Mum.
Call me back, love." Your voice, compressed
into a file the size of a sigh.

I write to you anyway — the price of eggs,
the leak in the roof, the dog asleep
by your chair at six, as if you might
still come home and step over him.

Some messages are not for sending.
Some are for keeping, like a coat
you will never wear again but cannot
give away, because it still smells of her.

"Mum, the dog still waits by your chair. Call me back."
"""


def main() -> int:
    # Self-check: entry must be UTF-8 text of 1-1000 characters, not only whitespace.
    if not (1 <= len(POEM) <= 1000):
        print(f"ERROR: poem is {len(POEM)} characters, must be 1-1000", file=sys.stderr)
        return 1
    if not POEM.strip():
        print("ERROR: poem is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(POEM)
    print(f"Wrote {len(POEM)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
