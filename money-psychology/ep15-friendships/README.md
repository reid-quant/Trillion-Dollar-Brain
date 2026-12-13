# Episode 15 · What Happens to Your Friendships When You Get Richer

**You own this:** keeping up with a richer circle has a price tag, and it compounds.

20,000 twenty-year runs of one number: $550 a month of upgraded dinners, trips and gifts to match a richer friend group, invested instead of spent.

## Run it

```
pip install -r requirements.txt && python sim.py
```

The random seed is fixed (`SEED = 15`), so you get the same numbers as the video. A run takes a few seconds. `results.txt` holds the full output of `python sim.py`.

## Hero numbers (run 12 Dec 2026)

| # | Result | Value |
|---|---|---|
| 1 | $550 a month for 20 years, invested | median **$254K** (middle half: $193K–$340K) |
| 2 | Money actually put in | $132K |
| 3 | Same, if the $550 rises 2.5% a year | median $313K |

## Inputs

| Input | Value | Status |
|---|---|---|
| Peer spending | $550 a month | ASSUMED (from the video) |
| Returns | Normal(7%, 15%) a year | GUESS |
| Horizon | 20 years | ASSUMED |

## Studies and data in the video

- Tesser, A. (1988). Toward a Self-Evaluation Maintenance Model of Social Behavior. *Advances in Experimental Social Psychology*.
- Festinger, L. (1954). A Theory of Social Comparison Processes. *Human Relations*.
- Gouldner, A. W. (1960). The Norm of Reciprocity. *American Sociological Review*.
- Harvard Study of Adult Development (Waldinger & Schulz).

## What it can't see

It prices one side only. It does not count what the dinners and trips are worth to you or to the friendship, and it cannot model friendships at all. Dollars are future dollars.

---

MODEL · NOT A FORECAST · NOT FINANCIAL ADVICE
