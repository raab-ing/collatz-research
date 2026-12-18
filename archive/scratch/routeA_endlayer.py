"""E_c[3^{-S_{L-q}} | end w] vs lag q from end -> end-layer profile of Lambda.
Store full c DP table C[t][w], then for each q insert weight 3^{-S} at step L-q.
S_{L-q}(w') = w'-(L-q)rho ; weight applied to c_{L-q,w'} then q more c-steps."""
import math, numpy as np
from numba import njit
RHO=math.log(2)/math.log(3); H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
LN3=math.log(3.0)

@njit(cache=True)
def build_C(Lmax):
    # C[t] = array over w (0..Lmax+1); store as 2D (Lmax+1)x(Lmax+2)
    C=np.zeros((Lmax+1,Lmax+2))
    C[0,0]=1.0; invmu=1.0/MU
    for L in range(1,Lmax+1):
        wmin=int(math.floor(L*RHO))+1
        for w in range(wmin,L+1):
            v=0.0
            if w<=L-1: v+=C[L-1,w]
            if w-1>=0 and w-1<=L-1 and (L-1<1 or w-1>=int(math.floor((L-1)*RHO))+1):
                v+=C[L-1,w-1]
            C[L,w]=v*invmu
    return C

@njit(cache=True)
def endlayer(C,L,q,y,wmax):
    # weight c_{L-q,w'} by 3^{-S_{L-q}(w')}, then q c-steps to L; return E[3^{-S}|end w]
    Lq=L-q
    d=np.zeros(wmax+2)
    wmin=int(math.floor(Lq*RHO))+1 if Lq>=1 else 0
    for wp in range(0,min(Lq,wmax)+1):
        cp=C[Lq,wp]
        if cp==0.0: continue
        S=wp-Lq*RHO
        w3=math.exp(-S*LN3)
        d[wp]=cp*w3
    invmu=1.0/MU
    for t in range(Lq+1,L+1):
        wmin=int(math.floor(t*RHO))+1
        nd=np.zeros(wmax+2)
        for w in range(wmin,min(t,wmax)+1):
            v=0.0
            if w<=t-1 and w<wmax+1: v+=d[w]
            if w-1>=0: v+=d[w-1]
            nd[w]=v*invmu
        d=nd
    w=int(round(L*RHO+y))
    cw=C[L,w]
    return d[w]/cw if cw>0 else np.nan

if __name__=='__main__':
    Lmax=1500; L=1400
    C=build_C(Lmax)
    for y in [1.0,3.0]:
        prof=[endlayer(C,L,q,y,Lmax+1) for q in range(0,31)]
        print(f'y={y}: '+' '.join(f'{v:.3f}' for v in prof))
