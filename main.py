"""One-line excuse writer for the make.fun bounty.

Writes a single excuse — the first thing a developer blurts out after
wiping production — to /output/entry.txt, where the sealed scorer gates
it (1-140 characters) and the judge compares it against the field.
"""

import os

FIRST_HALF = "I can restore it — I just need the backup."
SECOND_HALF = "Which was in the database. Which I deleted."
# One space joins the halves; the full line is 86 characters.
EXCUSE = FIRST_HALF + " " + SECOND_HALF

OUTPUT_PATH = "/output/entry.txt"
GATE_MIN = 1
GATE_MAX = 140


def write_excuse():
    line = EXCUSE.strip()
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise SystemExit("excuse is outside the 1-140 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as out:
        out.write(line + "\n")


if __name__ == "__main__":
    write_excuse()
