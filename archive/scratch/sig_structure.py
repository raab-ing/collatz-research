"""sig_structure.py — probe sigma-chain structure: excursion profile,
sigma_v vs clearance V_{u_v}, endpoint behavior, and the D/C ratio rate.
"""
import math, cmath
import numpy as np

RHO = math.log(2)/math.log(3)
ALPHA = 1.0/RHO
THETA = 2*math.pi/27

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_dp(k,d,L,m, ret_path=False, H=None):
    """forward DP f_v(sigma)->count; also backward b_v(sigma)->count.
    returns f (list of dicts), b (list of dicts)."""
    E=E_list(k,d,L,m)
    # forward
    f=[None]*(m+1); f[1]={0:1}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        maxs=max(f[v])
        arr=[0]*(maxs+gv+2)
        for s,c in f[v].items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            if H is not None and sp>H: continue
            lo=max(0,sp-gv+1); c=suff[lo]
            if c: nf[sp]=c
        f[v+1]=nf
        if not nf: break
    # backward: b[m](sigma)=1 for all sigma in support range
    # sigma_m max = max key of f[m]
    b=[None]*(m+2)
    maxsig=max(f[m].keys()) if f[m] else 0
    b[m]={s:1 for s in range(0,maxsig+1)}
    for v in range(m-1,0,-1):
        gv=E[v]-E[v-1]  # transition v->v+1 uses g_v = E[v]-E[v-1] (0-based E[v]=E_{v+1})
        # b_v(sigma) = sum_{sp<=sigma+gv-1} b_{v+1}(sp)
        maxs=max(b[v+1].keys()) if b[v+1] else 0
        # prefix sums of b[v+1]
        arr=[0]*(maxs+2)
        for s,c in b[v+1].items(): arr[s]=c
        pref=[0]*(len(arr)+1)
        for i in range(len(arr)): pref[i+1]=pref[i]+arr[i]
        nb={}
        # sigma range for b_v: 0..(maxs - gv +1)? sigma+gv-1<=maxs -> sigma<=maxs-gv+1
        for sig in range(0, maxs-gv+2):
            hi=sig+gv-1
            if hi<0: continue
            hi=min(hi,maxs)
            c=pref[hi+1]
            if c: nb[sig]=c
        b[v]=nb
    return f,b,E

def analyze(k,d,s):
    L=k-1-s; w0=d-2; m=w0
    f,b,E=sigma_dp(k,d,L,m)
    C=sum(f[m].values())
    # sigma profile: E[sigma_v] and max under uniform-path measure
    # uniform path measure: P(sigma_v=sig) = f[v][sig]*b[v][sig]/C
    print(f"=== (k,d)=({k},{d}) s={s} L={L} m={m} C={C:.4e} ===")
    # check sigma ~ alpha*(V-1): reconstruct a typical path? Instead check marginal moments
    Esig=[]; Vsig=[]
    for v in range(1,m+1):
        if f[v] is None or b[v] is None: continue
        tot=sum(f[v].values())
        # normalize: paths through (v,sig) = f[v][sig]*b[v][sig]; sum = C
        num=sum(sig*c*b[v].get(sig,0) for sig,c in f[v].items())
        Esig.append(num/C if C else 0)
    Esig=np.array(Esig)
    # print profile at quartiles
    idxs=[0, m//8, m//4, 3*m//8, m//2, 5*m//8, 3*m//4, 7*m//8, m-1]
    print("  v/m :  E[sigma_v]")
    for i in idxs:
        if 0<=i<len(Esig): print(f"   {i/m:.3f} : {Esig[i]:.3f}")
    print(f"  max E[sigma]={Esig.max():.3f} at v/m={Esig.argmax()/m:.3f};  E[sigma_1]={Esig[0]:.3f} E[sigma_m]={Esig[-1]:.3f}")
    # sigma_m distribution (endpoint)
    print("  sigma_m dist (top):", sorted(f[m].items(), key=lambda x:-x[1])[:6])
    # g-word stats in bulk vs tail
    g=[E[v]-E[v-1] for v in range(1,m)]
    from collections import Counter
    print("  g counts v=1..m-1:", Counter(g), " len", len(g))
    # tail: last 15 g values
    print("  last 15 g:", g[-15:])
    # where does E_v hit L (flat tail start)
    flatstart=next((v for v in range(1,m+1) if E[v-1]>=L-1), m+1)
    print(f"  E_v>=L-1 starts at v~{flatstart} (m={m}), tail len~{m-flatstart}")
    return C,f,b,E

for (k,d) in [(149,94),(233,147),(317,200)]:
    analyze(k,d,3)
    print()
