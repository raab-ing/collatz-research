"""Quantify kernel agreement T^{(k,d)}_n(u) vs T_n(u) [irrational] for n<=k,
and verify the univariate rational convolution  L*B(L)=sum_n tailwc(n) B(L-n).
"""
import math, json
from math import comb, floor, log, exp
import numpy as np

rho = math.log(2)/math.log(3)
recs=[tuple(r) for r in json.load(open('scratch/gf_route/records.json'))]

def minw_irr(t): return int(math.floor(t*rho))+1
def minw_rat(t,d,k): return (t*d)//k+1

print('=== kernel threshold comparison: floor(n*d/k) vs floor(n*rho), n<=k ===')
for (k,d) in [(27,17),(65,41),(149,94),(401,253),(5755,3631)]:
    ndiff=0; first=[]
    for n in range(1,k+1):
        a=(n*d)//k      # rational threshold-1 = floor(nd/k)
        b=int(math.floor(n*rho))  # irrational
        if a!=b:
            ndiff+=1
            if len(first)<5: first.append((n,a,b,n*d/k,n*rho))
    print(f'({k},{d}): #n<=k with floor(nd/k)!=floor(n*rho): {ndiff}  first={first}')

# For records, d/k < rho so nd/k < n*rho: floor(nd/k) <= floor(n*rho).
# Difference occurs when n*rho crosses integer but nd/k hasn't (or vice versa).

print('\n=== univariate rational convolution check ===')
def tailwc_rat(n,d,k):
    lo=(n*d)//k+1
    return sum(comb(n,b) for b in range(lo,n+1))

def ballot_rat(Lmax,d,k):
    dp={0:1}; B=[1]
    for t in range(1,Lmax+1):
        mw=(t*d)//k+1
        nd={}
        for w,c in dp.items():
            if w>=mw: nd[w]=nd.get(w,0)+c
            nw=w+1
            if nw>=mw: nd[nw]=nd.get(nw,0)+c
        dp=nd; B.append(sum(dp.values()))
    return B

for (k,d) in [(27,17),(46,29)]:
    Lmax=min(k,40)
    B=ballot_rat(Lmax,d,k)
    # check L*B(L) = sum_{n=1}^L tailwc(n) B(L-n)
    ok=True
    for L in range(1,Lmax+1):
        lhs=L*B[L]
        rhs=sum(tailwc_rat(n,d,k)*B[L-n] for n in range(1,L+1))
        if lhs!=rhs:
            ok=False; print(f'  ({k},{d}) L={L}: {lhs} vs {rhs} MISMATCH')
            break
    print(f'({k},{d}): convolution holds for L<= {Lmax}: {ok}')

print('\n=== tailwc_rat(n) growth: ratios & sqrt-law, larger n ===')
for (k,d) in [(27,17),(65,41),(149,94),(5755,3631)]:
    ns=list(range(50,201,10))
    tw=[tailwc_rat(n,d,k) for n in ns]
    # local growth rate estimate via log ratio over window
    print(f'({k},{d}):')
    for i in range(0,len(ns)-1,2):
        n0,n1=ns[i],ns[i+1]
        rate=(tw[i+1]/tw[i])**(1/(n1-n0))
        print(f'   n={n0}->{n1}: local mu~{rate:.6f}  tw*sqrt(n)/mu^n-ish')
