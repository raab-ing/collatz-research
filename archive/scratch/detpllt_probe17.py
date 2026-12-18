"""detpllt_probe17.py — DECISIVE: does period-product PF rate depend only on n2?
Same n2, maximally different arrangements, high-precision comparison.
Also vary H to check truncation effect on the 'density-only' observation.
"""
import numpy as np, math, random
def build_T(g,H):
    T=np.zeros((H+1,H+1))
    for sp in range(H+1):
        smin=max(0,sp-g+1); T[sp,smin:]=1.0
    return T
T1_cache={};T2_cache={}
def getT(g,H):
    if g==1:
        if H not in T1_cache: T1_cache[H]=build_T(1,H)
        return T1_cache[H]
    else:
        if H not in T2_cache: T2_cache[H]=build_T(2,H)
        return T2_cache[H]

def period_rate(word,H,iters=2000):
    M=None
    for g in word:
        T=getT(g,H)
        M=T.copy() if M is None else T@M
    n=len(word); v=np.ones(H+1)/(H+1)
    for _ in range(iters):
        w=M@v; nn=w.sum()
        if nn==0: return 0
        v=w/nn
    Mv=M@v; lam=float(v@Mv/(v@v))
    return lam**(1.0/n)

p=40;n2=20
random.seed(42)
def mkword(kind):
    if kind=='clustered': return [2]*n2+[1]*(p-n2)
    if kind=='spread':
        pos=set(int(round(i*p/n2))%p for i in range(n2)); return [2 if i in pos else 1 for i in range(p)]
    if kind=='random':
        w=[2]*n2+[1]*(p-n2);random.shuffle(w);return w
    if kind=='alt-ish':
        # 2s at even positions mostly
        w=[1]*p
        for i in range(0,p,2): w[i]=2
        # adjust count
        while sum(1 for g in w if g==2)>n2:
            i=random.choice([i for i,g in enumerate(w) if g==2]);w[i]=1
        while sum(1 for g in w if g==2)<n2:
            i=random.choice([i for i,g in enumerate(w) if g==1]);w[i]=2
        return w
for kind in ['clustered','spread','random','alt-ish','random2']:
    w=mkword(kind) if kind!='random2' else mkword('random')
    for H in [80,160]:
        r=period_rate(w,H)
        print(f"{kind:10s} H={H}: rate={r:.8f}")
    print()
