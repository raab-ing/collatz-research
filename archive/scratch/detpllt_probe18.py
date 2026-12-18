"""detpllt_probe18.py — arrangement spread vs period p: self-averaging?
For density ~0.585, compare clustered vs spread vs random rates at p=20,40,80,160.
"""
import numpy as np, math, random
def build_T(g,H):
    T=np.zeros((H+1,H+1))
    for sp in range(H+1):
        smin=max(0,sp-g+1); T[sp,smin:]=1.0
    return T
def period_rate(word,H=100,iters=800):
    M=None
    for g in word:
        T=build_T(g,H); M=T.copy() if M is None else T@M
    n=len(word); v=np.ones(H+1)/(H+1)
    for _ in range(iters):
        w=M@v; nn=w.sum()
        if nn==0: return 0
        v=w/nn
    Mv=M@v; lam=float(v@Mv/(v@v)); return lam**(1.0/n)
random.seed(1)
for p in [20,40,80,160]:
    n2=int(round(0.5849625*p))
    def mk(kind):
        if kind=='cl': return [2]*n2+[1]*(p-n2)
        if kind=='sp':
            pos=set(int(round(i*p/n2))%p for i in range(n2)); return [2 if i in pos else 1 for i in range(p)]
        w=[2]*n2+[1]*(p-n2);random.shuffle(w);return w
    rates={}
    for kind in ['cl','sp','r1','r2','r3']:
        w=mk(kind); rates[kind]=period_rate(w)
    spread=max(rates.values())-min(rates.values())
    print(f"p={p:3d} n2={n2} density={n2/p:.3f}: rates={ {k:round(v,5) for k,v in rates.items()} } spread={spread:.2e}")
