# Episode 12 · The Money Psychology of Every Generation

**You own this:** the same disciplined saver needs half again as long to reach a down payment today as in 1980.

20,000 runs per generation of one identical saver: 12% of income saved every year into a balanced portfolio until it reaches a 20% down payment on a home priced at that era's national price-to-income ratio. Only the ratio changes between generations.

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 12`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | Boomer (~1980), ratio 3.3 | median **6** years (middle half: 5–6) |
| 2 | Gen X (~1997), ratio 3.3 | median **6** years |
| 3 | Millennial (~2015), ratio 4.0 | median **7** years (6–8) |
| 4 | Gen Z (today), ratio 5.6 | median **9** years (8–10) |
| 5 | Gen Z against Boomer | **1.5x** as long |

## Inputs

| Input | Value | Status |
|---|---|---|
| Price-to-income ratios | 3.3 / 3.3 / 4.0 / 5.6 | SOURCED (Harvard Joint Center for Housing Studies: median existing single-family price / median household income) |
| Savings rate | 12% of income | ASSUMED |
| Down payment | 20% | ASSUMED |
| Portfolio | Normal(6%, 9%) a year, same for every era | GUESS |
| Income and home prices | both grow 3% a year, ±2% and ±4% noise | GUESS |

## Studies and data in the video

- Malmendier, U. & Nagel, S. (2011). Depression Babies: Do Macroeconomic Experiences Affect Risk Taking? *Quarterly Journal of Economics*.
- Kahn, L. B. (2010). The Long-Term Labor Market Consequences of Graduating from College in a Bad Economy. *Labour Economics*.
- Oreopoulos, P., von Wachter, T. & Heisz, A. (2012). The Short- and Long-Term Career Effects of Graduating in a Recession. *American Economic Journal: Applied Economics*.
- Harvard Joint Center for Housing Studies, *The State of the Nation's Housing* (price-to-income ratios).

## What it can't see

It uses national ratios, so it misses cities where the ratio is far higher or lower. It ignores mortgage rates (very high in 1980), student debt, rent, taxes and two-income households. Every era gets the same returns on purpose so that only the home price ratio differs.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
