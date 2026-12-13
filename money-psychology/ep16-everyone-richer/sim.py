"""Video 16: Why Everyone Seems Richer Than You. 20,000 households, 15 working years, fixed seed.
Each household: income lognormal (median $75k, sd 0.5 in logs); a 'show-off' taste t ~ Uniform(0,1) sets visible spending
(cars, trips, gear) = t * 25% of income + extra financed spending when t is high (debt at 9-24% APR);
savers put away what is left of a 15%-of-income 'free' budget, invested at Normal(7%, 15%). All weights are guesses.
'Flashiest' = top 20% by visible spending in dollars. Measure: share of them with net worth below the median household."""
import numpy as np
SEED=16; N=20000; Y=15
rng=np.random.default_rng(SEED)
inc=75000*np.exp(rng.normal(0,0.5,N)); t=rng.uniform(0,1,N)
apr=rng.uniform(0.09,0.24,N)
def run(debt_push=1.0):
    nw=np.zeros(N); debt=np.zeros(N); vis_total=np.zeros(N)
    for y in range(Y):
        free=0.15*inc
        vis=t*0.25*inc                        # visible spending
        financed=np.maximum(0,(t-0.5))*0.30*inc*debt_push   # big-ticket items put on loans/cards when taste is high
        cash_left=free-vis                       # can go negative -> more debt
        debt=debt*(1+apr)+financed+np.maximum(0,-cash_left)
        pay=np.minimum(debt,np.maximum(0,cash_left))
        debt-=pay; save=np.maximum(0,cash_left)-pay
        nw=nw*(1+rng.normal(0.07,0.15,N))+save
        vis_total+=vis+financed
    return nw-debt, vis_total
if __name__=="__main__":
    w,v=run()
    top=v>=np.percentile(v,80); med=np.median(w)
    print(f"Median net worth ${med:,.0f}. Flashiest 20%: {np.mean(w[top]<med):.0%} below the median; {np.mean(w[top]<0):.0%} below zero")
    print(f"Quietest 50% by visible spending: {np.mean(w[v<=np.percentile(v,50)]>med):.0%} above the median")
    w2,v2=run(0.0); top2=v2>=np.percentile(v2,80)
    print(f"No financed spending at all: flashiest 20% below median {np.mean(w2[top2]<np.median(w2)):.0%}")
