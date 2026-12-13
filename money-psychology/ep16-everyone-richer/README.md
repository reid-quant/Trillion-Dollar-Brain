# Episode 16 · Why Everyone Seems Richer Than You (Psychology Explains)

**You own this:** the spending you can see is a poor signal of the wealth you cannot.

20,000 households over 15 working years. Each has a random income and a random taste for visible spending (cars, trips, gear), with big-ticket items financed when that taste is high. The model then asks: of the flashiest 20%, how many sit below the median household's net worth?

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 16`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | Flashiest 20% by visible spending: below the median net worth | **97%** (the video says "over 94%") |
| 2 | Quietest 50% by visible spending: above the median | **84%** |
| 3 | Flashiest 20% with no financed spending at all | still 89% below the median |
| 4 | Median household net worth after 15 years | $33K |

## Inputs

| Input | Value | Status |
|---|---|---|
| Income | lognormal, median $75K | GUESS |
| Visible spending | taste × 25% of income | GUESS |
| Financed big-ticket spending | up to 15% of income a year at 9–24% APR when taste is above the middle | GUESS |
| Budget | 15% of income is free to spend or save | GUESS |
| Returns | Normal(7%, 15%) a year | GUESS |

## Studies and data in the video

- Stanley, T. J. & Danko, W. D. (1996). *The Millionaire Next Door*.
- Tversky, A. & Kahneman, D. (1973). Availability: A Heuristic for Judging Frequency and Probability. *Cognitive Psychology*.
- Federal Reserve Bank of New York, Quarterly Report on Household Debt and Credit.

## What it can't see

Every weight here is a guess and the result leans on them: the model assumes visible spending comes out of the same budget as saving, so flashy households lose almost by construction. It has no inherited wealth, no very high earners who can afford both, and no hidden family help.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
