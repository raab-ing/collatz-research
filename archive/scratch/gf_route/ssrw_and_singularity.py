"""1) Record (2,1): T_n = 2w_n - n is SSRW (steps +-1). Meander GF should be
   Catalan/algebraic. Verify F_{2,1}(z,u) coefficients vs Catalan/ballot numbers.

2) Singularity analysis of H_{k,d}(z,1) = sum_n z^n/n * tailWordCount_{k,d}(n):
   tailWordCount_{k,d}(n) = sum_{b>nd/k} C(n,b).  Check ~ mu_{k,d}^n n^{-1/2}
   and locate z0 = 1/mu_{k,d}; fit Puiseux (1 - z/z0)^{1/2}.
"""
import math, json
from math import comb, log, exp, sqrt, pi
import numpy as np

rho = math.log(2)/math.log(3)
alpha = math.log2(3.0)
H2 = -rho*math.log2(rho) - (1-rho)*math.log2(1-rho)
mu = 2.0**H2

# ---------- (1) SSRW record (2,1) ----------
print('=== record (2,1): SSRW meander ===')
# T_n = 2 w_n - n ; stay -> T-1, up -> T+1. Paths staying T_t>0 for t=1..L, end T_L.
# M(L,T): standard meander. Count via DP on T.
def ssrw_meander(Lmax):
    # dp[T] count, T>=1 ; start T_0=0 -> first step must be +1 (T=1)
    dp = {1:1}   # after 1 step? let's do t=0: dp={0:1} but kill <=0
    # do DP from t=0 with T=0 allowed only at t=0
    rows=[{0:1}]
    for t in range(1,Lmax+1):
        nd={}
        for T,c in dp.items():
            for dT in (-1,1):
                nT=T+dT
                if nT>0:   # strict survival (T_t>0)
                    nd[nT]=nd.get(nT,0)+c
        dp=nd; rows.append(dp)
    return rows

# But our count M_{k,d}(L,w) tracks w (up-count), T=2w-L. Let's get w-counts:
# w_t = (T_t + t)/2 ; for T_t>0 need w_t > t/2 = t*d/k with d=1,k=2 -> w_t>t/2.
def rat_dp(Lmax,d,k):
    dp={0:1}; rows=[dp]
    for t in range(1,Lmax+1):
        mw=(t*d)//k+1
        nd={}
        for w,c in dp.items():
            if w>=mw: nd[w]=nd.get(w,0)+c
            nw=w+1
            if nw>=mw: nd[nw]=nd.get(nw,0)+c
        dp=nd; rows.append(dp)
    return rows

rows21 = rat_dp(12,1,2)
print('M_{2,1}(L,w) rows:')
for L in range(1,9):
    print(f'  L={L}: {dict(sorted(rows21[L].items()))}')
# Compare with Catalan/ballot: paths staying >0 in w>t/2.
# ballotPosWeight-like: number of {0,+1} paths length L, w_t>t/2, end w.
# For SSRW meander ending T_L=T: count = (T/L)*binom(L,(L+T)/2) (cycle lemma) for T>0,L+T even.
# In w: T=2w-L -> w=(L+T)/2. M(L,w) should = ballot number.
print('\ncycle-lemma check M(L,w) = (T/L) binom(L,w) with T=2w-L:')
for L in [4,6,8]:
    for w,c in sorted(rows21[L].items()):
        T=2*w-L
        pred = (T/L)*comb(L,w) if (L+T)%2==0 else 0
        print(f'  L={L} w={w} T={T}: DP={c} cycle={pred:.1f} {"OK" if abs(c-pred)<1e-9 else "DIFF"}')

# ---------- (2) singularity of H_{k,d}(z,1) ----------
print('\n=== tailWordCount asymptotics & singularity ===')
def tail_wc(n,d,k):
    lo=(n*d)//k+1
    return sum(comb(n,b) for b in range(lo,n+1))

for (k,d) in [(27,17),(46,29),(65,41),(149,94)]:
    # compute tail_wc for n up to ~60, fit log tail ~ n ln mu_kd - 0.5 ln n + c
    ns=np.arange(10,61)
    tw=np.array([tail_wc(int(n),d,k) for n in ns],dtype=float)
    # growth rate: ratio successive
    r=tw[1:]/tw[:-1]
    # mu_kd estimate from log slope
    lny=np.log(tw)
    # fit lny = n*lnmu -0.5 ln n + c + e/n
    A=np.vstack([ns, -0.5*np.log(ns), np.ones_like(ns), 1.0/ns]).T
    coef,*_=np.linalg.lstsq(A,lny,rcond=None)
    lnmu=coef[0]; c0=coef[2]
    pred=A@coef
    rms=np.sqrt(np.mean((lny-pred)**2))
    print(f'({k},{d}): lnmu_fit={lnmu:.8f} -> mu={exp(lnmu):.8f} (mu_irr={mu:.8f}) c={c0:.4f} rms={rms:.4f}')
    print(f'    last ratios r(n)={r[-3:]}  r*sqrt? check n^-1/2: tw(n)*n^0.5/mu^n tail={tw[-1]*ns[-1]**0.5/exp(lnmu*ns[-1]):.4f}')
