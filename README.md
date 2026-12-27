# makefun-typing-dots

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/yeshen18260843523-arch/makefun-typing-dots/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/yeshen18260843523-arch/makefun-typing-dots/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

Everyone knows the small suspense of watching typing dots breathe on
screen, composing a whole reply in your head, and then getting
absolutely nothing. This entry gives that silence a kitchen, a clock,
and consequences.

> At 11:47 p.m. my sister's typing dots pulsed for a full minute, then died — so I ate the last dumpling she'd been about to claim.

The joke turns on a household rule nobody agreed to out loud: if you
were going to claim the last dumpling, you had to actually send the
message. Hesitation, in this house, is edible.

`main.py` keeps the sentence honest. It checks that the line is a
single line, fits the 140-character budget, mentions the typing dots,
and carries its late-night timestamp, then writes the exact sentence
to `/output/entry.txt` with no trailing newline and prints it.

## Run it

```bash
python3 main.py
```
