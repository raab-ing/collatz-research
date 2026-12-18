"""cfe_sigma_exact.py — exact Z_n for periodic g-patterns; identify closed forms.

sigma_{v+1} in [0, sigma_v + g_v - 1], sigma_1=0. g_v periodic pattern.
Z_n = #paths after n transitions (v=1..n+1 states). Compute for small n,
find GF / closed form / growth+poly.
"""
from fractions import Fraction
import math

def sigma_dp(glist):
    """returns list Z_0..Z_n (Z_0=1 at sigma_1=0)."""
    f={0:1}
    Z=[1]
    for gv in glist:
        if not f: Z.append(0); continue
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]: nf[sp]=suff[lo]
        f=nf
        Z.append(sum(f.values()))
    return Z

# constant g=2
print("g=2 constant:")
Z=sigma_dp([2]*30)
print("Z:",Z[:20])
print("ratios:",[Z[i+1]/Z[i] for i in range(1,15)])

print("\ng=(2,1) alternating:")
Z2=sigma_dp([2,1]*15)
print("Z:",Z2[:20])
print("ratios:",[round(Z2[i+1]/Z2[i],4) for i in range(1,14)])

print("\ng=(2,2,1) period3 (avg 5/3):")
Z3=sigma_dp([2,2,1]*10)
print("Z:",Z3[:20])

print("\ng=(2,2,2,1,1) period5 avg 8/5=1.6:")
Z5=sigma_dp([2,2,2,1,1]*8)
print("Z:",Z5[:22])
print("ratios:",[round(Z5[i+1]/Z5[i],4) for i in range(1,16)])

# try to identify: for g=2, is Z_n = something like 4^n/n? or central binomial?
print("\ng=2: Z_n * n / 4^n :", [round(Z[i]*i/(4.0**i),4) for i in range(2,20)])
print("g=2: Z_n / Catalan-ish :", [round(Z[i]/math.comb(2*i,i),4) for i in range(2,15)])
