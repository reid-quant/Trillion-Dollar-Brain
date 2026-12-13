"""Video 14: The Psychology of Old Money vs. New Money. 20,000 sixty-year runs from the same $5M, fixed seed.
New money: fixed spending of $325,000 a year (6.5% of the start) that rises with 3% inflation, 1.5% advisory fees,
  concentrated bets: yearly return Normal(8%, 30%) (guess).
Old money: spends 3.5% of whatever the portfolio is worth each year (flexes with markets), 0.1% fees,
  diversified: yearly return Normal(7%, 16%) (guess). Nominal dollars."""
import numpy as np
SEED=14; N=20000; Y=60; START=5e6; INF=0.03
def new_money(rng, inf=INF, sd=0.30, fee=0.015):
    w=np.full(N,START); spend=325000.0; dead=np.zeros(N,bool)
    for y in range(Y):
        w=w-spend; dead|=w<=0; w=np.where(dead,0,w)
        w=w*(1+rng.normal(0.08,sd,N)-fee); w=np.where(dead,0,np.maximum(w,0)); spend*=1+inf
    return w,dead
def old_money(rng):
    w=np.full(N,START)
    for y in range(Y):
        w=w*(1-0.035); w=w*(1+rng.normal(0.07,0.16,N)-0.001)
    return w
if __name__=="__main__":
    rng=np.random.default_rng(SEED)
    a,d=new_money(rng); b=old_money(rng)
    print(f"New money: wiped out in {d.mean():.0%} of runs, median end ${np.median(a):,.0f}")
    print(f"Old money: wiped out in {np.mean(b<=0):.0%} of runs, median end ${np.median(b):,.0f} (nominal); today's dollars ${np.median(b)/(1+INF)**Y:,.0f}")
    a2,d2=new_money(rng,inf=0.0); print(f"New money if spending never rises with inflation: wiped {d2.mean():.0%}, median ${np.median(a2):,.0f}")
