"""operator_fidelity2.py — normalized truncated survival recursion vs true DP.

Sv in R^K (S(1)..S(K)), S(0)=1.  J(a)=sum_{u>=a}Sv[u] for a>=1; J(0)=1+sum Sv.
S_{v+1}(t)=J(max(t-g_v+1,0))/Z_v,  Z_v=g_v+sum_{t=1}^K Sv[t].   (truncation err ~e^{-K})
Compare Sv(t) and mu_v=sum Sv[t] to true DP survival/mu.
"""
import numpy as np, math
from numba import njit
ALPHA=math.log(3)/math.log(2)
def gword(m):
    v=np.arange(1,m+1,dtype=np.float64);phi=(ALPHA*(v-1.0))%1.0
    return (phi>=2.0-ALPHA).astype(int)+1
@njit(cache=True)
def step(P,gv,H):
    S=np.zeros(H+2);acc=0.0
    for t in range(H+1,-1,-1):
        if t<=H:acc+=P[t]
        S[t]=acc
    mu=0.0
    for t in range(1,H+1):mu+=S[t]
    Z=gv+mu
    Pn=np.zeros(H+1)
    for n in range(H+1):
        u=n-gv+1
        if u<=0:val=1.0
        elif u>H+1:val=0.0
        else:val=S[u]
        Pn[n]=val/Z
    return Pn
K=40;m=20000;H=int(4*math.sqrt(m*math.log(m))+200);g=gword(m)
P=np.zeros(H+1);P[0]=1.0
Sv=np.zeros(K+1);Sv[0]=1.0  # Sv[t]=S_v(t), t=0..K ; init delta at sigma=0 -> S(0)=1,S(t>0)=0
for t in range(1,K+1):Sv[t]=0.0
for v in range(1,m):
    gv=int(g[v-1]);P=step(P,gv,H)
    # true survival
    Sall=np.zeros(H+2);a=0.0
    for t in range(H+1,-1,-1):
        if t<=H:a+=P[t]
        Sall[t]=a
    if v in (5000,10000,15000,19999):
        err=np.max(np.abs(Sv[1:K+1]-Sall[1:K+1]))
        mu_true=float((np.arange(H+1)*P).sum());mu_trunc=float(Sv[1:K+1].sum())
        print(f"v={v}: max|Sv-Strue|={err:.3e}  mu_true={mu_true:.5f} mu_trunc={mu_trunc:.5f}")
    # advance Sv (truncated normalized recursion)
    Z=gv+Sv[1:K+1].sum()
    Sn=np.zeros(K+1);Sn[0]=1.0
    # J(a) for a=0..K : J(0)=1+sum Sv[1:K+1]; J(a)=sum_{u=a}^K Sv[u] (a>=1); J(a>K)=0
    J=np.zeros(K+2)
    # compute suffix sums of Sv[0..K]
    suff=np.zeros(K+2)
    for u in range(K,0,-1):suff[u]=suff[u+1]+Sv[u]
    J[0]=1.0+Sv[1:K+1].sum()
    for a in range(1,K+1):J[a]=suff[a]
    for t in range(1,K+1):
        a=t-gv+1
        aa=a if a>=0 else 0
        aa=min(aa,K+1)
        Sn[t]=J[aa]/Z if aa<=K else 0.0
    Sv=Sn
