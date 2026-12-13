"""Video 15: What Happens to Your Friendships When You Get Richer.
20,000 twenty-year runs: the cost of matching $550 a month of upgraded peer spending instead of investing it.
Investment returns: yearly Normal(7%, 15%), applied monthly (stock index, guess). Fixed seed."""
import numpy as np
SEED=15; N=20000; Y=20
def run(monthly, grow=0.0):
    rng=np.random.default_rng(SEED); r=rng.normal(0.07,0.15,(N,Y)); rm=(1+r)**(1/12)-1; w=np.zeros(N)
    for m in range(Y*12): w=w*(1+rm[:,m//12])+monthly*(1+grow)**(m/12)
    return w
if __name__=="__main__":
    for g in (0.0,0.025):
        w=run(550,g); print(f"$550/month (rising {g:.1%}/yr) over 20 years: median ${np.median(w):,.0f}, 25-75% ${np.percentile(w,25):,.0f}-${np.percentile(w,75):,.0f}")
    print("Money put in (flat):", 550*240)
