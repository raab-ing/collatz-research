"""cfe_homogenize.py — (1) sigma distribution for medium record;
(2) does C depend on g-pattern arrangement or just 2-density?
"""
import math
from math import comb
import numpy as np

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def g_pattern(k,d,L,m):
    E=E_list(k,d,L,m)
    return [E[v]-E[v-1] for v in range(1,m)]

def sigma_dp(glist):
    f={0:1}; hist=[]
    for gv in glist:
        if not f: return 0,{}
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
    return sum(f.values()), f

# (1) sigma distribution for (233,147) s=3
k,d,s=233,147,3
L=k-1-s; m=d-2
g=g_pattern(k,d,L,m)
C,dist=sigma_dp(g)
print(f"(233,147) s=3 L={L} m={m}: C={C}")
items=sorted(dist.items())
tot=sum(dist.values())
# print deciles
cum=0
for sig,c in items:
    cum+=c
    if sig%2==0 or sig<6:
        pass
print("sigma support:", items[0], "...", items[-1])
print("sigma mean:", sum(s*c for s,c in items)/tot)
print("sigma top masses:", [(s,round(c/tot,4)) for s,c in items[:15]])
print("P(sigma>10)=%.4f P(sigma>20)=%.4f"%(sum(c for s,c in items if s>10)/tot, sum(c for s,c in items if s>20)/tot))

# (2) homogenization: same m, different g-arrangements with same #2s
print("\n=== homogenization test: m=60, compare arrangements ===")
m=60
import random
random.seed(1)
def count_g(g): return sigma_dp(g)[0]
# real-ish: need E-pattern; construct E directly for a record-like alpha
# use (149,94): k/d=1.585
def make_g(k,d,m):
    # E_v = min(ceil(k(v-1)/d), big) ; g_v=E_{v+1}-E_v for v=1..m-1
    # use large L so no clipping
    E=[]
    for v in range(1,m+2):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(Dv)
    return [E[v]-E[v-1] for v in range(1,m+1)][:m-1]

k,d=149,94
greal=make_g(k,d,m)
print("greal:",greal)
print("n2 =",greal.count(2),"n1=",greal.count(1),"n0=",greal.count(0))
Creal=count_g(greal)
# periodic with same density: period ~ (n2+n1)/gcd; build word with n2 twos n1 ones spread evenly
def spread_word(n2,n1,L):
    # evenly spaced twos among L positions
    pos=[round(i*(L)/n2) for i in range(n2)] if n2 else []
    w=[1]*L
    for p in pos: w[p]=2
    return w[:L]
# even spread of twos
Llen=len(greal)
w_even=spread_word(greal.count(2),greal.count(1),Llen)
print("w_even:",w_even,"C=",count_g(w_even))
# clustered twos
w_clu=[2]*greal.count(2)+[1]*greal.count(1)
print("w_clu C=",count_g(w_clu))
# reversed real
print("grev C=",count_g(greal[::-1]))
# random shuffles
for _ in range(3):
    wr=greal[:]; random.shuffle(wr); print("rand C=",count_g(wr))
print("Creal=",Creal)
