# Episode 18 · Why Your First $100,000 Changes Your Brain

**You own this:** the first $100,000 is the slowest money you will ever make, and almost all of it is your own deposits.

20,000 runs of $1,000 a month into a diversified portfolio, with the median time to each milestone.

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 18`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | $0 to $100K | median **6.6** years |
| 2 | $100K to $200K | **4.2** years |
| 3 | $200K to $300K | **2.8** years |
| 4 | $0 to $1M | **26.8** years |
| 5 | Share of the first $100K that came from deposits | **78%** |
| 6 | First $100K as a share of the whole journey to $1M | **25%** |

## Inputs

| Input | Value | Status |
|---|---|---|
| Deposits | $1,000 a month | ASSUMED |
| Returns | Normal(8%, 15%) a year | GUESS |
| Horizon | up to 40 years | ASSUMED |

## Studies and data in the video

- Charlie Munger's "first $100,000" remark, as widely reported from Berkshire Hathaway shareholder meetings in the 1990s.

## What it can't see

Deposits never rise with pay and returns ignore inflation, fees and taxes, so real timelines differ. The video's extra check ($1,300 a month reaches $100K in 5.3 years against 6.3 years for $1,000 a month with 2 points more return) was run on the same seed and is not printed by `sim.py`.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
