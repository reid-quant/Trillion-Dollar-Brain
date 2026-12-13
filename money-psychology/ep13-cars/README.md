# Episode 13 · Why Smart People Buy Cars They Can't Afford

**You own this:** the monthly payment hides the real price of a car: what the difference would have become.

20,000 thirty-year careers of two identical earners. **Driver 1** buys a new $55,000 car every six years on a 72-month loan at 7%. **Driver 2** buys a three-year-old $22,000 car every ten years in cash and invests whatever Driver 1 spends more each month. The script also prints the simpler version quoted in the video: a $450 a month difference, flat and rising with prices.

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 13`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | Average monthly car cost | Driver 1 **$1,205** · Driver 2 **$397** (difference $808) |
| 2 | Full model, Driver 2's invested difference after 30 years | median **$712K**; over $300K in 96% of runs |
| 3 | The video's $450 a month, rising 2.5% a year with prices | median **$599K**; over $300K in **92%**; over $500K in 64% |
| 4 | The same $450 a month held flat | median $449K; over $300K in 77% |

## Inputs

| Input | Value | Status |
|---|---|---|
| New car | $55K every 6 years, 72-month loan at 7% APR, trade-in worth 40% | ASSUMED |
| Used car | $22K every 10 years, cash, resale 20% | ASSUMED |
| Insurance and taxes | $2,400 a year new, $1,500 a year used | GUESS |
| Car price inflation | 2.5% a year | ASSUMED |
| Returns on the invested difference | Normal(7%, 15%) a year | GUESS |

## Studies and data in the video

- Kahneman, D., Knetsch, J. L. & Thaler, R. H. (1990). Experimental Tests of the Endowment Effect and the Coase Theorem. *Journal of Political Economy*.
- Freedman, J. L. & Fraser, S. C. (1966). Compliance Without Pressure: The Foot-in-the-Door Technique. *Journal of Personality and Social Psychology*.

## What it can't see

It leaves out repairs (higher on older cars), fuel, and any joy a new car brings. It assumes Driver 2 really invests the difference every month for 30 years, which few people do. Dollars are future dollars.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
