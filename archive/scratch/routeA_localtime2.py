"""E_c[Lambda_L|end w] with FULL w range. Lambda_L=sum_{p=0}^{L-1}3^{-S_p}.
B_{L,w}=sum_paths (sum_p 3^{-S_p}) mu^{-L};  C_{L,w}=c count.
B_{L,w}=mu^-1 sum_{w' in {w,w-1}}[B_{L-1,w'} + C_{L-1,w'}*3^{-(w'-(L-1)rho)}]."""
import math, numpy as np
from numba import njit
RHO=math.log(2)/math.log(3); H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
LN3=math.log(3.0)

@njit(cache=True)
def run(Lmax, ytargets):
    nt=len(ytargets)
    out=np.full((nt,Lmax+1),np.nan)
    C=np.zeros(Lmax+2); B=np.zeros(Lmax+2)
    C[0]=1.0; B[0]=0.0
    invmu=1.0/MU
    for L in range(1,Lmax+1):
        wmin=int(math.floor(L*RHO))+1
        NC=np.zeros(Lmax+2); NB=np.zeros(Lmax+2)
        for w in range(wmin,L+1):
            cv=0.0; bv=0.0
            # predecessors w' in {w (stay), w-1 (up)} at time L-1
            for wp in (w,w-1):
                if wp<0 or wp>L-1: continue
                if L-1>=1 and wp<int(math.floor((L-1)*RHO))+1: continue
                cp=C[wp]
                if cp==0.0: continue
                bp=B[wp]
                Ssrc=wp-(L-1)*RHO
                w3=math.exp(-Ssrc*LN3)
                cv+=cp*invmu
                bv+=(bp+cp*w3)*invmu
            NC[w]=cv; NB[w]=bv
        C,B=NC,NB
        for iy in range(nt):
            yt=ytargets[iy]; w=int(round(L*RHO+yt))
            if w<wmin or w>L or C[w]<=0: continue
            out[iy,L]=B[w]/C[w]
    return out

if __name__=='__main__':
    yt=np.array([1.0,2.0,3.0,4.0,5.0])
    Lmax=2500
    r=run(Lmax,yt)
    Ls=np.array([50,100,300,1000,2000,2500])
    for iy in range(len(yt)):
        print(f'y={yt[iy]}: '+' '.join(f'L{L}:{r[iy,L]:.4f}' for L in Ls if r[iy,L]==r[iy,L]))
