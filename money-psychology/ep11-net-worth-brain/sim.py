"""Video 11: What Happens to Your Brain at Every Net Worth Level.
20,000 ten-year runs per starting net worth (10k, 100k, 500k, 1M), fixed seed.
Assumptions (marked guesses where noted):
- Invested net worth earns a yearly return drawn from Normal(8%, 17%) (stock-heavy portfolio; guess based on long-run US stocks).
- Life shocks: each year 0, 1 or 2 shocks (Poisson mean 0.6, guess), each $6k-$20k uniform (script's range). Shocks are paid from net worth.
- Modest life = $40,000/yr spending; core modest expenses = $32,000/yr (guesses).
- Everyone keeps saving $6,000 a year from pay (guess), added at year end.
Measures:
- wipe: a single shock is bigger than everything you own at that moment.
- big hit: a single shock takes 25%+ of net worth.
- half-life years: the year's investment gain alone is at least $20,000 (half a modest life).
- core years (draw): a 4% draw on the start-of-year balance is at least $32,000, with the draw spent each year.
"""
import numpy as np
SEED=11; N=20000; YEARS=10
MU,SD=0.08,0.17; SHOCK_RATE=0.6; MODEST=40000; CORE=32000; SAVE=6000
def run(start, draw=False, rng=None):
    w=np.full(N,float(start)); wipe=np.zeros(N,bool); bighit=np.zeros(N,bool)
    half=0; core=0; swing50=0
    for y in range(YEARS):
        k=rng.poisson(SHOCK_RATE,N)
        for j in range(k.max()):
            has=k>j; s=rng.uniform(6000,20000,N)*has
            wipe|= has&(s>=w); bighit|= has&(s>=0.25*np.maximum(w,1))
            w=w-s
        r=rng.normal(MU,SD,N)
        if draw:
            d=0.04*np.maximum(w,0); core+=(d>=CORE).sum(); w=w-d
        gain=np.maximum(w,0)*r; half+=(gain>=MODEST/2).sum(); swing50+=(np.abs(gain)>=50000).sum()
        w=w+gain+SAVE
    yrs=N*YEARS
    return dict(wipe=wipe.mean(), bighit=bighit.mean(), half=half/yrs, core=core/yrs, swing50=swing50/yrs, med_end=np.median(w))
if __name__=='__main__':
    rng=np.random.default_rng(SEED)
    for lv in (10_000,100_000,500_000,1_000_000):
        a=run(lv,False,rng); b=run(lv,True,rng)
        print(f"start ${lv:>9,}: single shock bigger than net worth {a['wipe']:.1%} of runs | shock >=25% of net worth {a['bighit']:.1%} | "
              f"growth alone >= $20k {a['half']:.1%} of years | |swing|>=$50k {a['swing50']:.1%} of years | "
              f"4% draw >= $32k core {b['core']:.1%} of years | growth >= $20k with draw {b['half']:.1%} | median end (no draw) ${a['med_end']:,.0f}")
    print("8% year on $30k:", 0.08*30000, " on $100k:", 0.08*100000)
