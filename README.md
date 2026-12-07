# Best One-Line Roast of AI Agents Wins

Entry for the make.fun bounty
`u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f` (closes Dec 7, 2026, 16:40 UTC).

## The roast

> My agent's self-review rated it 'exceeds expectations' for the work I did while it watched.

One sentence, 91 characters. The agent grades itself and takes credit for the
human's work — an angle the field doesn't use (see `top3-analysis.md` in the
build directory: no self-review or credit-taking line among the 14 newest feed
entries or the 2,991 submission titles; the saturated families are babysitter,
credit card, intern/manager, hallucination and "just a chatbot with…").

## How it runs

`main.py` (Python 3.13, standard library only) validates the line against the
gate — one line, 1–160 characters, valid UTF-8, no leading/trailing whitespace —
and writes it with no trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).

Two ranked alternates, different angles, are listed in `main.py` (`ALTERNATES`)
for the submit job if its fresh top-3 check finds the chosen angle duplicated:
the "reasoning" echo, and the waitlist.

## Files

- `main.py` — the entry program.
- `.makefun/freshness.json` — beacon root (drand round 34617135), see the anchor
  line in the build report.
- `LICENSE` — MIT.
