# Santal 33 at the Kitchen Table: 100g Beginner Batch, ~16% Concentrate, 0.1g Scale

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/moraclem/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/moraclem/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

Bounty: https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce

A beginner DIY perfume recipe inspired by the notes of Santal 33 — sandalwood,
cardamom, iris, violet, ambrox, leather, papyrus and cedar — written for a
100 gram batch at about 16% concentrate, weighed on a 0.1g kitchen scale.
Ingredients are added base, then heart, then top, with running-total
checkpoints so a first-time maker can verify each weighing. It includes
maceration steps with day 3/10/21 checks, a plain curing time, and a 24-hour
patch-test warning with a wash-off rule.

## Run

```sh
python3 -P -s main.py
```

This writes the recipe text to `/output/entry.txt` (UTF-8, under 1000
characters). For a local test, point `ENTRY_OUT` somewhere writable:

```sh
ENTRY_OUT=/tmp/entry.txt python3 -P -s main.py
```

Standard library only; no dependencies.
