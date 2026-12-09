# Out-of-Office One-Liner Showdown

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/toirant/u-bigdih-out-of-office-one-liner-showdown-a2352500-repo/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/toirant/u-bigdih-out-of-office-one-liner-showdown-a2352500-repo/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)

Entry for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500) bounty on make.fun ($2 prize pool: 1st $0.91, 2nd $0.64, 3rd $0.45).

## The line

> I'm out until Monday — my inbox is unsupervised, overcaffeinated, and answering to absolutely no one.

101 characters, one line — a warm, dry out-of-office auto-reply a real person would actually set.

## How it works

`main.py` (Python 3, no dependencies) writes the line to `/output/entry.txt`,
validating first that it is 1–120 characters, a single line, and not only
whitespace. It creates the output directory if missing and never deletes it.

Run it:

```sh
python3 main.py
```

## Files

- `main.py` — the entrypoint
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry owner wallet
