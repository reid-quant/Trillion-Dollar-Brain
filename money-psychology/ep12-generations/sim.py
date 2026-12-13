"""Video 12: The Money Psychology of Every Generation.
20,000 runs per generation of the same disciplined saver: 12% of income saved every year into a balanced portfolio
until it reaches a 20% down payment on a home priced at that era's national price-to-income ratio.
Ratios (median existing single-family home price / median household income, Harvard JCHS):
  Boomer ~1980: 3.3 (1980-1999 mostly 3.1-3.4)   Gen X ~1997: 3.3   Millennial ~2015: 4.0 (2011 3.3, 2017 4.2)   Gen Z today: 5.6 (2022 record)
Assumptions (marked guesses): income grows 3%/yr +/- 2% noise; home prices grow with income +/- 4% noise a year (ratio wanders);
balanced portfolio return Normal(6%, 9%) a year (60/40-style, guess, same for every era so only the ratio differs).
"""
import numpy as np
SEED=12; N=20000; SAVE=0.12; DOWN=0.20
GENS=[("Boomer (~1980)",3.3),("Gen X (~1997)",3.3),("Millennial (~2015)",4.0),("Gen Z (today)",5.6)]
def years_to_down(ratio,rng):
    inc=np.ones(N); price=np.full(N,ratio); bal=np.zeros(N); yrs=np.full(N,np.nan)
    for y in range(1,41):
        bal=bal*(1+rng.normal(0.06,0.09,N))+SAVE*inc
        inc=inc*(1+rng.normal(0.03,0.02,N)); price=price*(1+rng.normal(0.03,0.04,N))
        hit=np.isnan(yrs)&(bal>=DOWN*price); yrs[hit]=y
    return yrs
if __name__=="__main__":
    rng=np.random.default_rng(SEED); res={}
    for g,r in GENS:
        y=years_to_down(r,rng); res[g]=np.median(y)
        print(f"{g:20s} ratio {r}: median {np.median(y):.0f} years (25-75%: {np.percentile(y,25):.0f}-{np.percentile(y,75):.0f})")
    print("Gen Z vs Boomer:", round(res["Gen Z (today)"]/res["Boomer (~1980)"],2),"x")
