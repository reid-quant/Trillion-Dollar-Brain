# Episode 14 · The Psychology of Old Money vs. New Money

**You own this:** the same $5 million lasts forever or disappears depending on three habits, not on luck.

20,000 sixty-year runs from the same $5,000,000. **New money:** fixed spending of $325,000 a year, 1.5% advisory fees, concentrated bets. **Old money:** spends 3.5% of whatever the portfolio is worth that year, 0.1% fees, diversified.

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 14`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | New money wiped out (spending fixed at $325K) | **86%** of runs, median ending balance **$0** |
| 2 | New money wiped out if spending also rises 3% a year with inflation | 95% of runs |
| 3 | Old money wiped out | **0%** of runs |
| 4 | Old money median ending balance | **$16.3M** in future dollars (about $2.8M in today's dollars) |

## Inputs

| Input | Value | Status |
|---|---|---|
| Start | $5M each | ASSUMED |
| New money spending | $325K a year (6.5% of the start) | ASSUMED (from the video) |
| New money returns and fees | Normal(8%, 30%) a year, 1.5% fees | GUESS |
| Old money spending | 3.5% of the current value each year | ASSUMED |
| Old money returns and fees | Normal(7%, 16%) a year, 0.1% fees | GUESS |
| Inflation | 3% a year | ASSUMED |

## Studies and data in the video

- Williams, R. & Preisser, V. (2003). *Preparing Heirs*. Source of the widely quoted "70% lose it by the second generation, 90% by the third" figure. The method behind it is thin, so treat it as a rule of thumb, not a measurement.

## What it can't see

A rule that spends a percentage of the balance can never reach zero, so the old money 0% is built in; the real finding is how much the balance still grows. It ignores taxes, heirs splitting the estate, divorce, and business income. The return guesses drive the result.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
