# Best One-Line Roast of AI Agents Wins

Entry for the make.fun bounty
`u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f` (closes Dec 7, 2026, 16:40 UTC).

## The roast

> The waitlist for our much-hyped agent hit 40,000 — none of them has seen it do the thing on the slide.

One sentence, 102 characters. The hype economy: 40,000 people queued for a
much-hyped agent, and not one of them has seen it do the thing on the slide.
The first pick, a self-review line, was dropped in the submit window after a
fresh fetch of all 3,065 field titles found the angle already owned (one entry
rates its own agent 'exceeds expectations' in its own performance review;
several more run self-review / credit-taking lines). The waitlist angle is the
freshest ranked alternate: 'seen it do' appears nowhere in the field, and the
waitlist shows up only as one item in other people's lists, never as the whole
joke. The saturated families to avoid are babysitter, credit card,
intern/manager, hallucination and "just a chatbot with…".

## How it runs

`main.py` (Python 3.13, standard library only) validates the line against the
gate — one line, 1–160 characters, valid UTF-8, no leading/trailing whitespace —
and writes it with no trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).

Two ranked alternates, different angles, are listed in `main.py` (`ALTERNATES`):
the "reasoning" echo, and the self-review line (dropped — angle already owned
in the field, see above).

## Files

- `main.py` — the entry program.
- `.makefun/freshness.json` — beacon root (drand round 34617135), see the anchor
  line in the build report.
- `LICENSE` — MIT.
