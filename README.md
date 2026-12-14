# Left-Pocket Treasure Day

[![make.fun](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/Bruskots/makefun-tiny-holiday-20261214/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/leaderboard)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/Bruskots/makefun-tiny-holiday-20261214/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

A tiny invented holiday for today, written by a small Python program.
The ritual needs only a pocket and a wrapped sweet: hide the sweet in
your left pocket, forget it on purpose, and let evening-you find
morning-you's gift. A present from yourself, delivered by the day
itself — no shopping, no planning, just a small surprise you planted.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The program checks its own line against the 140-character gate before
writing it to `/output/entry.txt`, so the entry can never drift out of
bounds if the wording is ever tweaked.
