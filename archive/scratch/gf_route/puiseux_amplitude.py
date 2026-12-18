"""Puiseux prediction for free-count amplitude.

H(z,1) = sum_n tailwc(n) z^n / n ;  z0 = 1/mu.
Near z0: H ~ A_H - B_H sqrt(1-mu z),  B_H = 2 sqrt(pi) * c_eff
where tailwc(n) ~ c_eff * mu^n * n^{-1/2} (sawtooth-averaged).
Then B(z)=e^{H} ~ e^{A_H} exp(-B_H sqrt(1-muz))
=> [z^L]B ~ e^{A_H} * B_H * mu^L * L^{-3/2} / (2 sqrt(pi))
        = e^{A_H} * c_eff * mu^L * L^{-3/2}.

Compute A_H = sum_n tailwc(n)/(n mu^n)  and c_eff = mean_n tw*sqrt(n)/mu^n.
Compare e^{A_H} c_eff  vs observed Bnorm mean ~10.6.
"""
import math
from math import comb, log, exp, sqrt, pi, lgamma, floor
import numpy as np

rho=math.log(2)/math.log(3); alpha=math.log2(3.0)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho); mu=2.0**H2
lnmu=math.log(mu)

def minw(t): return int(math.floor(t*rho))+1

def tailwc_over_mun(n):
    """tailwc(n)/mu^n = sum_{b>=minw(n)} C(n,b)/mu^n via log-gamma."""
    lo=minw(n)
    # log C(n,b) = lgamma(n+1)-lgamma(b+1)-lgamma(n-b+1)
    s=0.0
    lnn=lgamma(n+1)
    for b in range(lo,n+1):
        lc=lnn-lgamma(b+1)-lgamma(n-b+1)
        s+=math.exp(lc - n*lnmu)
    return s

N=1500
tw=[]
for n in range(1,N+1):
    tw.append(tailwc_over_mun(n))
tw=np.array(tw)   # tw[n-1] = tailwc(n)/mu^n

# c_eff: average of tw[n]*sqrt(n) over large n (sawtooth mean)
ns=np.arange(1,N+1)
for lo in (300,600,1000):
    m=ns>=lo
    c_eff=np.mean(tw[m-1]*np.sqrt(ns[m-1]))
    print(f'c_eff (mean tw*sqrt(n)/mu^n, n>={lo}): {c_eff:.4f}')
# also median
m=ns>=300
print('median:', np.median(tw[m-1]*np.sqrt(ns[m-1])))

# A_H = sum_n tw[n-1]/n  (tw already /mu^n)
AH=np.sum(tw/ns)
print(f'A_H = sum tailwc(n)/(n mu^n) = {AH:.6f}   (partial to N={N})')
# tail correction ~ sum_{n>N} c n^{-3/2}/n? tw[n]/n ~ c n^{-3/2}; tail ~ c*2/sqrt(N)
c_eff=np.mean(tw[ns>=300]*np.sqrt(ns[ns>=300]))
print(f'est tail of A_H beyond N: ~{c_eff*2/math.sqrt(N):.4f}')

c_eff=np.mean(tw[ns>=600]*np.sqrt(ns[ns>=600]))
amp=math.exp(AH)*c_eff
print(f'\nPREDICTED Bnorm amplitude = e^A_H * c_eff = {math.exp(AH):.4f} * {c_eff:.4f} = {amp:.4f}')
print('OBSERVED Bnorm mean ~10.6 (range 10.3-10.9)')

# Also compute H(z,1) directly near z0 for a Puiseux fit (optional sanity)
# H(z)=sum tw[n-1] * (mu z)^n / n   [since tailwc(n) z^n/n = tw[n-1] (mu z)^n /n]
def H_of_z(z):
    x=mu*z
    return float(np.sum(tw * x**ns / ns))
for eps in [0.05,0.02,0.01,0.005]:
    z=(1-eps)/mu
    Hv=H_of_z(z)
    print(f'  z=(1-{eps})/mu: H={Hv:.5f}')
