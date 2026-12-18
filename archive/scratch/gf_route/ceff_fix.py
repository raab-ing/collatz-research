import math
from math import comb, log, exp, sqrt, pi, lgamma, floor
import numpy as np
rho=math.log(2)/math.log(3); alpha=math.log2(3.0)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho); mu=2.0**H2
lnmu=math.log(mu)
def minw(t): return int(math.floor(t*rho))+1
def tailwc_over_mun(n):
    lo=minw(n); s=0.0; lnn=lgamma(n+1)
    for b in range(lo,n+1):
        lc=lnn-lgamma(b+1)-lgamma(n-b+1)
        s+=math.exp(lc-n*lnmu)
    return s
N=2500
tw=np.array([tailwc_over_mun(n) for n in range(1,N+1)])  # tw[i]=tailwc(i+1)/mu^{i+1}
ns=np.arange(1,N+1,dtype=float)
# correct pairing: for mask m on ns, tw index = ns-1
def c_eff(lo,hi):
    m=(ns>=lo)&(ns<hi)
    vals=tw[(ns[m].astype(int))-1]*np.sqrt(ns[m])
    return float(np.mean(vals)), float(np.median(vals)), float(np.min(vals)), float(np.max(vals))
for lo,hi in [(300,600),(600,1000),(1000,1500),(1500,2000),(2000,2500),(400,2400)]:
    mn,md,mn2,mx=c_eff(lo,hi)
    print(f'n[{lo},{hi}): mean={mn:.4f} median={md:.4f} min={mn2:.4f} max={mx:.4f}')
AH=float(np.sum(tw/ns))
print('A_H partial:',AH)
