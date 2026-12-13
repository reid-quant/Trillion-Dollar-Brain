"""Video 18: Your First $100k Changes Your Brain. 20,000 runs of $1,000 a month into a diversified portfolio,
yearly return Normal(8%, 15%) (guess) applied monthly. Median time to each milestone. Fixed seed."""
import numpy as np
SEED=18; N=20000; YMAX=40
rng=np.random.default_rng(SEED); r=rng.normal(0.08,0.15,(N,YMAX)); rm=(1+r)**(1/12)-1
w=np.zeros(N); goals=[100e3,200e3,300e3,1e6]; hit={g:np.full(N,np.nan) for g in goals}; dep_at100=np.full(N,np.nan)
for m in range(YMAX*12):
    w=w*(1+rm[:,m//12])+1000
    for g in goals:
        new=np.isnan(hit[g])&(w>=g); hit[g][new]=(m+1)/12
        if g==100e3: dep_at100[new]=(m+1)*1000/w[new]
if __name__=="__main__":
    med={g:np.nanmedian(hit[g]) for g in goals}
    print(f"0->100k {med[100e3]:.1f} yrs; 100k->200k {np.nanmedian(hit[200e3]-hit[100e3]):.1f}; 200k->300k {np.nanmedian(hit[300e3]-hit[200e3]):.1f}; 0->1M {med[1e6]:.1f} yrs")
    print(f"share of the first $100k that came from deposits: median {np.nanmedian(dep_at100):.0%}")
    print(f"first 100k share of the 1M journey: {med[100e3]/med[1e6]:.0%}")
