"""What You'd Do With Your Last $100 -- make.fun entry.

Writes one short original line to /output/entry.txt: the entrant spends
their last $100 on a $65 haircut, a $25 shirt, and $10 in the collection
plate, then walks into a job interview looking like a man who still has
a hundred dollars -- because that is the only way to get another one.
The line won a 10-candidate duel against the judge's brief (exact spend
to the dollar, concrete moment, plain words, twist in the last clause).
The line is a single constant: no input is read, nothing is generated
at run time, so two runs always produce byte-identical output.
"""

import os
import sys

# Winner of a 10-candidate duel against the judge's brief (concrete +
# honest + specific numbers/names + a real reason, twist in the last
# clause, deadpan). 192 characters, inside the 1-280 gate; $65 + $25 +
# $10 = $100 exactly, one line, no wasted words.
ENTRY_TEXT = (
    "A $65 haircut, a $25 shirt, and $10 in the collection plate \u2014 "
    "I'd walk into my job interview looking like a man who still has "
    "a hundred dollars, because that's the only way to get another one."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    """Validate the line against the competition gate, then write it."""
    text = ENTRY_TEXT
    if (
        not text.strip()
        or not MIN_CHARS <= len(text) <= MAX_CHARS
        or "\n" in text
        or "\r" in text
    ):
        print(
            "entry out of gate: %d chars (must be %d-%d, one line)"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
