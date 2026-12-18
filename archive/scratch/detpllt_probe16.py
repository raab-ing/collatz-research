"""detpllt_probe16.py — does g-word ARRANGEMENT extremize C at fixed 2-density?
Compute period-product PF rate for period-p words with ~58.5% 2s in different
arrangements: clustered (2s first), balanced (evenly spread), random, Sturmian-ish.
Rate = rho(prod_{v} T_{g_v})^{1/p} on truncated sigma {0..H}.
"""
import numpy as np, math
ALPHA=math.log(3)/math.log(2); p2=ALPHA-1.0

def build_T(g,H):
    T=np.zeros((H+1,H+1))
    for sp in range(H+1):
        smin=max(0,sp-g+1); T[sp,smin:]=1.0
    return T

def period_rate(word,H=120,iters=300):
    # M = prod T_{g_v} over one period (order matters - noncommutative)
    M=None
    for g in word:
        T=build_T(g,H)
        M=T if M is None else T@M   # apply T_{g_1} first: F -> T_{g1}F ... order: M = T_last...T_first
    # power iterate for PF eigenvalue
    n=len(word); v=np.ones(H+1)/(H+1)
    for _ in range(iters*n):
        w=M@v; nn=w.sum()
        if nn==0: return 0
        v=w/nn
    Mv=M@v; lam=float(v@Mv/(v@v))
    return lam**(1.0/n)

p=40
n2=int(round(p2*p))  # number of 2s
# arrangements
def clustered(): 
    return [2]*n2+[1]*(p-n2)
def balanced():
    # spread 2s evenly (Sturmian-like): Bresenham
    w=[]; cnt=0
    for i in range(p):
        # place 2 at positions where frac crosses
        w.append(2 if (cnt+n2)/p > (i)/p*0 else 1)  # placeholder
    # simpler: evenly spaced 2 positions
    pos=set(int(round(i*p/n2))%p for i in range(n2))
    return [2 if i in pos else 1 for i in range(p)]
import random
random.seed(0)
def randword():
    w=[2]*n2+[1]*(p-n2); random.shuffle(w); return w
# true Sturmian g* first p symbols
def sturmian(p):
    return [2 if (math.ceil(ALPHA*(v+1))-math.ceil(ALPHA*v))==2 else 1 for v in range(p)]

for name,word in [("sturmian",sturmian(p)),("clustered",clustered()),("balanced",balanced()),("random1",randword()),("random2",randword()),("random3",randword())]:
    n2w=sum(1 for g in word if g==2)
    r=period_rate(word,H=140)
    print(f"{name:10s} n2={n2w}/{p} rate={r:.5f}")
print("target Lam=2.83951 ; annealed~3.11 ; Catalan g=2 ->4")
