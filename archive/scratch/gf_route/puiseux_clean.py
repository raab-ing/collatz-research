"""Clean recompute: c_eff, A_H(+tail), predicted amplitude vs observed.
Then u-dependent singularity z0(u): T_n(u) growth rate mu(u).
"""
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
tw=np.array([tailwc_over_mun(n) for n in range(1,N+1)])
ns=np.arange(1,N+1)
# c_eff: mean of tw*sqrt(n) over windows (sawtooth Cesaro)
for lo,hi in [(400,800),(800,1200),(1200,1600),(1600,2000),(2000,2500)]:
    m=(ns>=lo)&(ns<hi)
    print(f'n[{lo},{hi}): mean tw*sqrt(n)={np.mean(tw[m-1]*np.sqrt(ns[m-1])):.4f}  median={np.median(tw[m-1]*np.sqrt(ns[m-1])):.4f}')
# overall mean n>=400
m=ns>=400
c_eff=float(np.mean(tw[m-1]*np.sqrt(ns[m-1])))
print('c_eff overall n>=400:',c_eff)

AH=float(np.sum(tw/ns))
# tail beyond N: tw[n]/n ~ c_eff n^{-3/2} -> integral c_eff*2/sqrt(N)
tail=c_eff*2/math.sqrt(N)
print(f'A_H(partial N={N})={AH:.5f}  tail~{tail:.4f}  A_H~{AH+tail:.5f}')
amp=math.exp(AH+tail)*c_eff
print(f'predicted amplitude e^A_H*c_eff = {amp:.4f}   observed Bnorm mean ~10.6')

# ---------- u-dependent singularity ----------
print('\n=== mu(u): growth rate of T_n(u)=sum_{b>n rho} C(n,b) u^b ===')
def T_n_u(n,u):
    lo=minw(n); lnn=lgamma(n+1); s=0.0
    for b in range(lo,n+1):
        lc=lnn-lgamma(b+1)-lgamma(n-b+1)+b*log(u)
        s+=math.exp(lc)
    return s
# compute log T_n(u)/n for several u, n=200..400, see convergence to M(u)
for u in [0.5,1.0,1.3,1.5,1.7,1.7095,2.0,3.0,5.0]:
    vals=[]
    for n in (200,300,400):
        Tu=T_n_u(n,u)
        vals.append(log(Tu)/n)
    M=max(vals)  # crude
    print(f'u={u:7.4f}: ln T_n(u)/n at n=200,300,400 = {["%.5f"%v for v in vals]}')
# theoretical M(u)=max_{x>rho}[h(x)+x ln u]
def h(x): return -x*log(x)-(1-x)*log(1-x)
for u in [0.5,1.0,1.3,1.5,1.7,1.7095,2.0,3.0,5.0]:
    xs=np.linspace(rho+1e-6,0.9999,20000)
    Mv=np.max(h(xs)+xs*log(u))
    # boundary candidate
    Mb=h(rho)+rho*log(u)
    print(f'  u={u:7.4f}: M_theory={Mv:.6f} (bulk) vs boundary {Mb:.6f} -> mu(u)={exp(Mv):.6f}')
