"""Write the housecat's one-line apology to $MAKEFUN_OUTPUT_DIR/entry.txt.

One sentence, no genuine regret: the cat apologises for knocking a full
cup of coffee onto the keyboard, blames the human's placement, and lands
the joke in the last few words. Output is fixed, so repeated runs are
byte-identical.
"""

import os
import sys

SENTENCE = (
    "I'm sorry your coffee is all over the keyboard, but it was squatting "
    "in my sunspot, so I evicted it - the keys needed a bath anyway."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
