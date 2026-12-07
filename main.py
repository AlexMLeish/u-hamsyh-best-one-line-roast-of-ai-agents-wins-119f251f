#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes one roast line (a single sentence, at most 160 characters) to
/output/entry.txt, where the make.fun gate and judge read it.

The roast, and why it is the one: the hype economy — 40,000 people queued
for a much-hyped agent, and not one of them has seen it do the thing on
the slide. The field roasts what agents DO to us (bill, babysit, rewrite,
meet); this one roasts the queue itself, the product that is all waitlist
and no demo. The turn is the last clause: 40,000 waiting vs zero witnesses.

The first pick, a self-review line, was dropped in the submit window: a
fresh fetch of all 3,065 field titles (Dec 7, 21:46 Dhaka) found the angle
already owned — one entry rates its own agent 'exceeds expectations' in
its own performance review, and several more run self-review / credit-taking
lines. The waitlist line is the freshest ranked alternate: 'seen it do'
appears nowhere in the field, and the waitlist shows up only as one item
in other people's lists, never as the whole joke.
"""

import os
import sys

# The chosen roast. Single sentence, no trailing newline in the file.
ROAST = "The waitlist for our much-hyped agent hit 40,000 \u2014 none of them has seen it do the thing on the slide."

# Ranked alternates, kept here for the record. Each is a different angle:
# 1. the "reasoning" echo — the agent thinks hard, then returns the prompt.
#    (The field has several reasoning lines, so this stays a backup only.)
# 2. the self-review — dropped: the angle is already owned in the field
#    (one entry rates its own agent 'exceeds expectations' in its own
#    performance review; several more run self-review / credit-taking lines).
ALTERNATES = [
    "My agent spent twenty minutes 'reasoning', then returned the answer I had already written in the prompt.",
    "My agent's self-review rated it 'exceeds expectations' for the work I did while it watched.",
]


def check_line(line):
    """Enforce the competition gate on the line before writing it."""
    if not line or not line.strip():
        raise ValueError("roast line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if len(line) != len(line.strip()):
        raise ValueError("roast line has leading or trailing whitespace")
    if len(line) > 160:
        raise ValueError("roast line is %d chars, over the 160 cap" % len(line))
    line.encode("utf-8")  # raises if the line is not valid text
    return line


def main():
    line = check_line(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
