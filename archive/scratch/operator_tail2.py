"""operator_tail2.py — find where P_v's exponential tail breaks down.

Dump P_v[n] for n up to ~600 at v~50000 and look for a 'shoulder' / heavier tail
at n ~ sqrt(v) or larger. If P_v[n] ~ e^{-0.94 n} held uniformly, mu_v would
converge exponentially; the v^{-1.15} must live in a non-exponential tail.
"""
import math, numpy as np
from numba import njit

ALPHA = math.log(3.0)/math.log(2.0)
def gword(m):
    v = np.arange(1, m+1, dtype=np.float64)
    phi = (ALPHA*(v-1.0)) % 1.0
    return (phi >= 2.0-ALPHA).astype(np.int64) + 1

@njit(cache=True)
def step(P, gv, H):
    S = np.zeros(H+2); acc=0.0
    for t in range(H+1,-1,-1):
        if t<=H: acc+=P[t]
        S[t]=acc
    mu=0.0
    for t in range(1,H+1): mu+=S[t]
    Z=gv+mu
    Pn=np.zeros(H+1)
    for n in range(H+1):
        u=n-gv+1
        if u<=0: val=1.0
        elif u>H+1: val=0.0
        else: val=S[u]
        Pn[n]=val/Z
    return Pn

if __name__=='__main__':
    m = 50000
    H = int(4*math.sqrt(m*math.log(m)) + 200)   # ~ sqrt(m)~ sqrt(5e4*10.8)~735 -> H~3100
    g = gword(m)
    P = np.zeros(H+1); P[0]=1.0
    for v in range(1,m):
        gv=int(g[v-1]); P=step(P,gv,H)
    print("v=",m,"H=",H,"mu=",sum(np.arange(H+1)*P))
    # survival tail in log scale: S(t)=P(sigma>=t)
    S=np.zeros(H+2);acc=0.0
    for t in range(H+1,-1,-1):
        if t<=H:acc+=P[t]
        S[t]=acc
    # print S(t) at log-spaced t
    ts=[1,2,3,5,8,12,18,25,35,50,70,100,140,200,280,400,560,800,1100,1500,2100,2900]
    print(" t        S(t)          log S(t)     local slope")
    prev=None
    for t in ts:
        if t<=H:
            ls=math.log(S[t]) if S[t]>0 else -np.inf
            sl = (ls-prev[1])/(t-prev[0]) if prev else 0
            print(f"{t:6d}  {S[t]:.3e}  {ls:10.3f}   {sl:8.3f}")
            prev=(t,ls)
    # also print P[n] for n=30..200 every 10
    print("\nP[n] n=30..200 step10:")
    for n in range(30,201,10):
        print(f" n={n:4d}  P={P[n]:.3e}  log={math.log(P[n]) if P[n]>0 else -np.inf:.2f}")
    np.save("op_P50000.npy",P)
