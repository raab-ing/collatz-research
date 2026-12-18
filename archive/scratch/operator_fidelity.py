"""operator_fidelity.py — verify truncated matrix cocycle reproduces mu_v / S_v.

F_{v+1}=L_{g_v}F_v (augmented St index 0..K, St(0)=1).  Unnormalized.
True S_v(t)=P_v(sigma>=t).  Relation: F_v proportional to (1,S_v(1),...,S_v(K))?
Check: run DP for P_v -> S_v, and matrix product -> F_v, compare normalized.
"""
import numpy as np, math
from numba import njit
ALPHA=math.log(3)/math.log(2)
K=40
def build(g):
    M=np.zeros((K+1,K+1));M[0,0]=1.0
    for t in range(1,K+1):
        lo=max(t-g+1,0)
        for u in range(lo,K+1):M[t,u]=1.0
    return M
M={1:build(1),2:build(2)}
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
m=20000;H=int(4*math.sqrt(m*math.log(m))+200);g=gword(m)
P=np.zeros(H+1);P[0]=1.0
F=np.zeros(K+1);F[0]=1.0
for v in range(1,m):
    gv=int(g[v-1]);P=step(P,gv,H);F=M[gv]@F
    nrm=np.linalg.norm(F)
    if nrm>0:F=F/nrm
    if v in (5000,10000,15000,19999):
        # true survival S_v(t), t=0..K
        St=np.zeros(K+1);acc=0.0
        # recompute survival from P
        Sall=np.zeros(H+2);a=0.0
        for t in range(H+1,-1,-1):
            if t<=H:a+=P[t]
            Sall[t]=a
        for t in range(0,K+1):St[t]=Sall[t]
        # F normalized by coordinate 0: Fn[t]=F[t]/F[0] should equal St[t]
        Fn=F/F[0]
        err=np.max(np.abs(Fn[1:]-St[1:]))
        mu_true=float((np.arange(H+1)*P).sum())
        mu_F=float(np.sum(Fn[1:]))  # sum S(t) t=1..K ~ mu (truncated)
        print(f"v={v}: max|Fn-St|={err:.3e}  mu_true={mu_true:.4f} mu_F(trunc)={mu_F:.4f}")
