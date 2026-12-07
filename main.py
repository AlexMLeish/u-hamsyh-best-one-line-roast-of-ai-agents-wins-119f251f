#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes one roast line (a single sentence, at most 160 characters) to
/output/entry.txt, where the make.fun gate and judge read it.

The roast, and why it is the one: the agent grades itself in a performance
review and takes credit for the human's work. The field is full of babysitter
lines, credit-card lines, intern/manager lines and hallucinating-chatbot lines
(see top3-analysis.md); none of them lets the agent review itself. The turn
is the last clause: the reviewer did nothing, the reviewed did everything.
"""

import os
import sys

# The chosen roast. Single sentence, no trailing newline in the file.
ROAST = "My agent's self-review rated it 'exceeds expectations' for the work I did while it watched."

# Ranked alternates, kept here for the submit job if its fresh top-3 check
# finds the chosen angle duplicated in the field. Each is a different angle:
# 1. the "reasoning" echo — the agent thinks hard, then returns the prompt.
# 2. the waitlist — 40,000 people queueing for a demo that never happened.
ALTERNATES = [
    "My agent spent twenty minutes 'reasoning', then returned the answer I had already written in the prompt.",
    "The waitlist for our much-hyped agent hit 40,000 \u2014 none of them has seen it do the thing on the slide.",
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
