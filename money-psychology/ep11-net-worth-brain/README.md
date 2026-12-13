# Episode 11 · What Happens to Your Brain at Every Net Worth Level

**You own this:** the same surprise bill is a disaster at $10,000 and a rounding error at $500,000, and your brain knows it.

20,000 ten-year runs from each of four starting points ($10,000, $100,000, $500,000 and $1,000,000). Every run gets the same kind of market years and the same kind of surprise bills. The model counts how often one bill is bigger than everything you own, how often a year of growth covers half a modest life, and how often a 4% draw covers core living costs.

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 11`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | $10,000: one surprise bill is bigger than everything you own | **78%** of runs |
| 2 | $100,000: the same | **1.6%** of runs (14% see one bill take a quarter of net worth) |
| 3 | $500,000: a year of growth alone covers half a modest life ($20K) | about **6 in 10** years (61%) |
| 4 | $500,000: the balance swings by $50K or more in a year | 67% of years |
| 5 | $1,000,000: a 4% draw covers $32K of core living costs | **85%** of years |
| 6 | Median balance after ten years, no draw | $10K → about -$2K · $100K → $157K · $500K → $928K · $1M → $1.89M |

## Inputs

| Input | Value | Status |
|---|---|---|
| Returns | Normal(8%, 17%) a year | GUESS (stock-heavy portfolio) |
| Surprise bills | 0 to 2 a year (Poisson, mean 0.6), $6K–$20K each | GUESS (range from the video) |
| Modest life / core costs | $40K a year / $32K a year | GUESS |
| Savings from pay | $6K a year | GUESS |
| Draw | 4% of the start-of-year balance | ASSUMED |

## Studies and data in the video

- Mani, A., Mullainathan, S., Shafir, E. & Zhao, J. (2013). Poverty Impedes Cognitive Function. *Science*.
- Deci, E. L. & Ryan, R. M. Self-determination theory (autonomy as a core psychological need).
- Donnelly, G. E., Zheng, T., Haisley, E. & Norton, M. I. (2018). The Amount and Source of Millionaires' Wealth (Moderately) Predict Their Happiness. *Personality and Social Psychology Bulletin*.

## What it can't see

It does not model income, job loss, taxes, debt or anything about how a person feels. The "brain" part of the video comes from the studies, not from this code. The bill sizes and the cost of a modest life are guesses; change them and the percentages move, but the order of the four levels does not.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
