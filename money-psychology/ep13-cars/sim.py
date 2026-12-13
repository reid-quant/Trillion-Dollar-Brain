"""Video 13: Why Smart People Buy Cars They Can't Afford.
20,000 thirty-year careers, two identical earners, fixed seed.
Driver 1: new $55,000 car every 6 years, 72-month loan at 7% APR, trades in the old car (worth 40% after 6 years).
Driver 2: 3-year-old used car for $22,000 every 10 years (cash, paid from the same budget), sells the old one for 20%.
Car prices rise 2.5%/yr. Insurance+taxes: new car $2,400/yr, used car $1,500/yr (guesses), both rising 2.5%/yr.
Each month Driver 2 invests whatever Driver 1 spends more on the car that month (Driver 1 budget is the yardstick);
when Driver 2 buys a car, the investment covers it. Investment returns: monthly from Normal(7%, 15%) a year (stock index, guess).
"""
import numpy as np
SEED=13; N=20000; Y=30; M=Y*12; INF=0.025
def pmt(p,r=0.07/12,n=72): return p*r/(1-(1+r)**-n)
def cost_paths():
    c1=np.zeros(M); c2=np.zeros(M); loans=[]
    for m in range(M):
        yr=m/12; f=(1+INF)**yr
        if m%72==0:
            price=55000*f; trade=0.40*55000*(1+INF)**(yr-6) if m>0 else 0
            loans.append((m,pmt(price-trade)))
        c1[m]=sum(p for s,p in loans if s<=m<s+72)+2400*f/12
        c2[m]=1500*f/12
        if m%120==0:
            c2[m]+=22000*f-(0.20*22000*(1+INF)**(yr-10) if m>0 else 0)
    return c1,c2
if __name__=="__main__":
    c1,c2=cost_paths(); diff=c1-c2
    rng=np.random.default_rng(SEED)
    r=rng.normal(0.07,0.15,(N,Y)); rm=(1+r)**(1/12)-1
    w=np.zeros(N)
    for m in range(M):
        w=w*(1+rm[:,m//12])+diff[m]
    print(f"Driver 1 average monthly car cost {c1.mean():,.0f}; Driver 2 {c2.mean():,.0f}; average difference {diff.mean():,.0f}/month")
    print(f"Driver 1 yearly car cost yr1 {c1[:12].sum():,.0f}; used car yr2 {c2[12:24].sum():,.0f}")
    print(f"30-year gap (Driver 2's invested difference): median ${np.median(w):,.0f}; >$300k in {np.mean(w>300000):.0%} of runs; >$500k in {np.mean(w>500000):.0%}")
    print(f"25-75%: ${np.percentile(w,25):,.0f} - ${np.percentile(w,75):,.0f}")

def flat(monthly, grow=0.0, seed=SEED):
    rng=np.random.default_rng(seed); r=rng.normal(0.07,0.15,(N,Y)); rm=(1+r)**(1/12)-1; w=np.zeros(N)
    for m in range(M): w=w*(1+rm[:,m//12])+monthly*(1+grow)**(m/12)
    return w
if __name__=="__main__":
    for g in (0.0, INF):
        w=flat(450,g)
        print(f"Script's $450/month difference (growing {g:.1%}/yr): median ${np.median(w):,.0f}; >$300k in {np.mean(w>300000):.0%}; >$500k in {np.mean(w>500000):.0%}")
