"""cfe_sigma_chain.py — verify sigma-chain DP == rat_ballot C(L,w0), study structure.

C = # sigma-paths: sigma_1=0, sigma_{v+1} in [0, sigma_v + g_v - 1], v=1..m-1,
where g_v = E_{v+1}-E_v, E_v=min(ceil(k(v-1)/d), L), m=d-2.
DP over sigma (dict). Compare exact C. Also dump sigma stats & g-pattern.
"""
import math, json
from math import comb

def rat_ballot_dp(L,k,d,w0):
    dp={0:1}
    for t in range(1,L+1):
        nd={}
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                if k*nw > t*d:
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp.get(w0,0)

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count(k,d,L,m, ret_dist=False):
    """count sigma paths. sigma index v=1..m. f_v(sigma)."""
    E=E_list(k,d,L,m)
    g=[E[v]-E[v-1] for v in range(1,m)]  # g_v for v=1..m-1 -> E[v]-E[v-1] 0-based E[v]=E_{v+1}
    # f: dict sigma->count at current v (start v=1, sigma=0)
    f={0:1}
    # transition for step v->v+1 uses g_v = E_{v+1}-E_v = g[v-1] (0-based)
    for v in range(1,m):
        gv=E[v]-E[v-1]   # E[v] is E_{v+1}
        # sigma' in [0, sigma+gv-1]; count = sigma+gv (if >=1)
        # f'[sp] = sum_{sigma >= sp-gv+1} f[sigma]
        # suffix sums of f
        maxs=max(f) if f else -1
        # build suffix sum array
        # f keys are sigma values 0..maxs
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        # suffix sums
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1):
            suff[i]=suff[i+1]+arr[i]
        nf={}
        # sigma' ranges 0..maxs+gv-1 ; f'[sp]=suff[max(0,sp-gv+1)]
        for sp in range(0, maxs+gv):
            lo=sp-gv+1
            if lo<0: lo=0
            c=suff[lo]
            if c: nf[sp]=c
        f=nf
        if not f: break
    total=sum(f.values())
    if ret_dist: return total,f,g,E
    return total

RECS=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147)]
print("=== sigma-chain count vs rat_ballot DP ===")
allok=True
for k,d in RECS:
    for s in [3,4,5,6,7,8,10,12,15]:
        L=k-1-s; w0=d-2; m=w0
        if L<=0 or w0<=0 or w0>L: continue
        C=rat_ballot_dp(L,k,d,w0)
        Sc=sigma_count(k,d,L,m)
        ok = (Sc==C)
        if not ok: allok=False
        print(f"(k,d)=({k},{d}) s={s:2d} L={L:3d} m={m:3d} C={C} sigma={Sc} {'OK' if ok else 'FAIL'}")
print("ALL OK" if allok else "FAILURES PRESENT")

# structure dump for one case
k,d,s=27,17,3
L=k-1-s; m=d-2
E=E_list(k,d,L,m)
g=[E[v]-E[v-1] for v in range(1,m)]
tot,dist,_,_=sigma_count(k,d,L,m,ret_dist=True)
print(f"\n(27,17) s=3: L={L} m={m} E={E}")
print(f"g sequence (len {len(g)}): {g}")
print(f"sigma final dist: max sigma={max(dist)}, total={tot}")
import statistics
print("sigma dist:", dict(sorted(dist.items())))
