"""erg_periodic.py — mu_v for periodic g-words: does the 1/v drift persist?
Periodic env -> mu_v should be periodic + drift.  Reveals mechanism.
"""
import math
import numpy as np
from erg_mu import dp_mu

def run(name, g, m):
    H=int(4.0*math.sqrt(m*math.log(max(m,3)))+150)
    logC,mu,f=dp_mu(m,g,H)
    print(f"=== {name} m={m} === logC={logC:.4f}")
    vv=np.arange(1,m+1); muv=mu[1:m+1]
    # look at last period: mu_v pattern
    p=len(set(g.tolist())) # not period; pass period separately
    return mu,logC

m=60000
# g=(2,1) alternating period 2
g21=np.tile([2,1],m//2+1)[:m-1].astype(np.int64)
mu21,lc21=run('g=(2,1) alt',g21,m)
# g=(2,2,1) period3
g221=np.tile([2,2,1],m//3+1)[:m-1].astype(np.int64)
mu221,lc221=run('g=(2,2,1)',g221,m)
# g=2 const already have; g=(2,2,2,1) period4 avg1.75
g2221=np.tile([2,2,2,1],m//4+1)[:m-1].astype(np.int64)
mu2221,lc2221=run('g=(2,2,2,1)',g2221,m)

for name,mu in [('g21',mu21),('g221',mu221),('g2221',mu2221)]:
    seg=mu[m//2:]
    print(f"{name}: mu mean={seg.mean():.4f} min={seg.min():.4f} max={seg.max():.4f}")
    # period detection: last 20 values
    print("  last 16 mu:",np.round(mu[-17:-1],4))
    # deviation from period-mean: does it decay?
    # fit mu_v = P_{v mod p} + c/v : estimate c via block means of (mu - periodmean)
np.save("mu_g21.npy",mu21); np.save("mu_g221.npy",mu221); np.save("mu_g2221.npy",mu2221)
