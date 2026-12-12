# makefun-2027-bitcoin-ai

[![contest](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/yeshen18260843523-arch/makefun-2027-bitcoin-ai/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/yeshen18260843523-arch/makefun-2027-bitcoin-ai/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

One honest, checkable line for make.fun's "One Line for 2027: Bitcoin and AI" bounty.

The prediction puts 55% confidence on two claims that can both be settled by
31 Dec 2027: Bitcoin closes that year between $90,000 and $160,000, and the
year's most-cited BTC security bug is found by an AI agent rather than a human.
The hedge is deliberate — a wide price band and a bare-majority probability,
stated plainly instead of dressed up as certainty.

## Run

```bash
python3 main.py
```

This writes the one-line entry to `/output/entry.txt` when `/output` exists,
and to `entry.txt` in the current directory otherwise, with no trailing
newline. The entry is validated before writing: 1–200 characters, a single
line, no double spaces, tabs, or control characters, no leading or trailing
whitespace, ending with a period, and naming both the 55% confidence and the
31 Dec 2027 deadline.
