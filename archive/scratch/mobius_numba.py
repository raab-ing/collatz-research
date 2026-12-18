"""DP computing normalized pgf G_v(x) checkpoints + tail for Sturmian g-word (s=3, unclamped {1,2})."""
import math, numpy as np
from numba import njit
ALPHA=math.log(3)/math.log(2)

def compute_g(m,L):
    v=np.arange(1,m+1,dtype=np.float64)
    bl=np.floor(ALPHA*(v-1.0))+1.0
    E=np.minimum(bl,float(L))
    return np.diff(E).astype(np.int64)

@njit(cache=True)
def dp_checkpoints(m, g, H, xs, tail_t, chk_every, chk_start):
    """normalized DP; at each checkpoint store G_v(x) on xs, tail P(sig>t) on tail_t, mu."""
    f=np.zeros(H+1); f[0]=1.0
    S=np.zeros(H+2)
    chk=list(range(chk_start,m,chk_every))
    nchk=len(chk)
    nx=len(xs); nt=len(tail_t)
    G=np.zeros((nchk,nx)); TAIL=np.zeros((nchk,nt)); MU=np.zeros(nchk); VV=np.zeros(nchk)
    ci=0
    for v in range(1,m):
        gv=int(g[v-1])
        # suffix sums
        acc=0.0
        for i in range(H,-1,-1):
            acc+=f[i]; S[i]=acc
        muv=0.0
        for i in range(H+1): muv+=i*f[i]
        Z=gv+muv
        # update f
        for sp in range(H+1):
            lo=sp-gv+1
            if lo<0: lo=0
            if lo>H: f[sp]=0.0
            else: f[sp]=S[lo]/Z
        if ci<nchk and (v+1)==chk[ci]:
            # G_v(x)=sum f x^sig ; tail P(sig>t)
            for j in range(nx):
                x=xs[j]; s=0.0; xp=1.0
                for i in range(H+1):
                    s+=f[i]*xp; xp*=x
                G[ci,j]=s
            # tail: P(sig>t)=sum_{sig>t} f ; compute suffix once
            acc=0.0
            # need P(sig>t_j) for each t_j: suffix sums of f
            # S2[i]=sum_{k>=i}f[k]
            # reuse: build suffix
            # (do inline)
            # first compute suffix into a temp via reverse cumsum is awkward in numba; do direct
            for j in range(nt):
                t=int(tail_t[j]); s=0.0
                for i in range(t+1,H+1): s+=f[i]
                TAIL[ci,j]=s
            MU[ci]=muv; VV[ci]=v+1; ci+=1
            if ci>=nchk: break
    return G,TAIL,MU,VV,chk
