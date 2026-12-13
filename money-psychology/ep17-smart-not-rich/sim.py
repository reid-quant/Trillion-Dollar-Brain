"""Video 17: Why Smart People Aren't Rich. 20,000 twenty-five-year runs, two people saving $12,000 a year (fixed seed).
Perfectionist: keeps savings in cash (2%) for the first 5 years while researching, then invests everything, but in 30% of
years (random, more likely after a down year) sits fully in cash. Doer: invested every year from day one.
Stocks: yearly Normal(8%, 16%) (guess). Cash: 2%."""
import numpy as np
SEED=17; N=20000; Y=25; SAVE=12000; CASH=0.02
rng=np.random.default_rng(SEED)
r=rng.normal(0.08,0.16,(N,Y))
def perfectionist(p_out=0.30):
    w=np.zeros(N); prev=np.zeros(N)
    for y in range(Y):
        if y<5: out=np.ones(N,bool)
        else:
            p=np.where(prev<0, min(1,p_out*1.6), p_out*0.75)   # scarier after a red year; averages ~30%
            out=rng.uniform(size=N)<p
        g=np.where(out,CASH,r[:,y]); w=(w+SAVE)*(1+g); prev=r[:,y]
    return w
def doer():
    w=np.zeros(N)
    for y in range(Y): w=(w+SAVE)*(1+r[:,y])
    return w
if __name__=="__main__":
    a=perfectionist(); b=doer(); gap=b-a
    print(f"Perfectionist median ${np.median(a):,.0f}; doer median ${np.median(b):,.0f}; difference of medians ${np.median(b)-np.median(a):,.0f}; median gap ${np.median(gap):,.0f}; doer ahead {np.mean(b>a):.0%}")
