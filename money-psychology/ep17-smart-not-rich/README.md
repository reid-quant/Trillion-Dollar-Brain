# Episode 17 · Why Smart People Often Aren't Rich (Psychology Explains)

**You own this:** waiting for the perfect plan costs more than a mediocre plan started today.

20,000 twenty-five-year runs of two people who each save $12,000 a year. **The perfectionist** keeps it in cash for five years while researching, then invests, but sits out about 30% of years (more often after a down year). **The doer** is invested every year from day one.

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 17`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | Median after 25 years | perfectionist **$618K** · doer **$813K** |
| 2 | Difference of medians | **$195K** |
| 3 | Doer ends ahead | **82%** of runs |
| 4 | Split check: the five-year delay alone | about $45K |
| 5 | Split check: sitting in cash 30% of years alone | about $173K |

## Inputs

| Input | Value | Status |
|---|---|---|
| Savings | $12K a year each | ASSUMED |
| Stocks | Normal(8%, 16%) a year | GUESS |
| Cash | 2% a year | ASSUMED |
| Perfectionist | 5 years in cash, then out of the market about 30% of years | GUESS |

## Studies and data in the video

- Zagorsky, J. L. (2007). Do You Have to Be Smart to Be Rich? The Impact of IQ on Wealth, Income and Financial Distress. *Intelligence*.
- West, R. F., Meserve, R. J. & Stanovich, K. E. (2012). Cognitive Sophistication Does Not Attenuate the Bias Blind Spot. *Journal of Personality and Social Psychology*.

## What it can't see

The perfectionist's behaviour is invented to match the story; real over-thinkers vary. The split-check figures come from a separate run with the same seed and are not printed by `sim.py`. Sitting in cash wins in the runs where the market falls hard, which is why the doer is ahead in 82%, not 100%.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
