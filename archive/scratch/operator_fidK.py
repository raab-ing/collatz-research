import numpy as np, math, sys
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
def advSv(Sv,gv,K):
    Z=gv+Sv[1:K+1].sum()
    suff=np.zeros(K+2)
    for u in range(K,0,-1):suff[u]=suff[u+1]+Sv[u]
    J=np.zeros(K+2);J[0]=1.0+Sv[1:K+1].sum()
    for a in range(1,K+1):J[a]=suff[a]
    Sn=np.zeros(K+1);Sn[0]=1.0
    for t in range(1,K+1):
        a=t-gv+1;aa=max(a,0);aa=min(aa,K+1)
        Sn[t]=J[aa]/Z if aa<=K else 0.0
    return Sn
K=int(sys.argv[1]) if len(sys.argv)>1 else 40
m=int(sys.argv[2]) if len(sys.argv)>2 else 20000
H=int(4*math.sqrt(m*math.log(m))+200);g=gword(m)
P=np.zeros(H+1);P[0]=1.0;Sv=np.zeros(K+1);Sv[0]=1.0
for v in range(1,m):
    gv=int(g[v-1]);P=step(P,gv,H);Sv=advSv(Sv,gv,K)
Sall=np.zeros(H+2);a=0.0
for t in range(H+1,-1,-1):
    if t<=H:a+=P[t]
    Sall[t]=a
err=np.max(np.abs(Sv[1:K+1]-Sall[1:K+1]))
mt=float((np.arange(H+1)*P).sum());mc=float(Sv[1:K+1].sum())
print(f'K={K} m={m}: maxerr={err:.3e} mu_true={mt:.5f} mu_trunc={mc:.5f} dmu={abs(mt-mc):.3e}')
