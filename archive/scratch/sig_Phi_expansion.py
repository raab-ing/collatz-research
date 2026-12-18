"""sig_Phi_expansion.py — compute Phi_{k,s}=D/C for records via NORMALIZED
sigma-chain DP carrying BOTH untwisted count (cc) and twisted mass (cr,ci).
Tracks logC (real) and logD=(re,im); Phi = exp(logD - logC).

Fits Phi = L_s + K_s/L (+ higher) to confirm gamma=1 and extract K_s,
and checks for log(L)/L contamination.
"""
import math, sys, json
import numpy as np
from numba import njit

RHO = math.log(2)/math.log(3)
ALPHA = 1.0/RHO
THETA = 2*math.pi/27

def upper_records(max_weight, max_length):
    rows=[]; best=None
    for weight in range(1, max_weight+1):
        length=math.ceil(weight*ALPHA)
        if length<=weight*ALPHA: length+=1
        eps=length-weight*ALPHA
        if best is None or eps<best:
            best=eps; rows.append((length,weight))
    return [r for r in rows if r[0]<=max_length]

@njit(cache=True)
def logC_logD(k,d,L,m,H):
    """Normalized DP -> (logC, logD_re, logD_im).
    Carries cc (count), cr,ci (twisted mass) each normalized separately.
    Vertex weight a_v(sigma)=exp(-i*theta*3^{-V_v(sigma)}) applied on arrival
    at state sigma at step v (v=1..m); V_v=(v-1)-(E_v-sigma-1)*rho.
    """
    E=np.zeros(m+1,dtype=np.int64)
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E[v]=min(Dv,L)
    cc=np.zeros(H+1); cr=np.zeros(H+1); ci=np.zeros(H+1)
    cc[0]=1.0; cr[0]=1.0; ci[0]=0.0
    logC=0.0; lDr=0.0; lDi=0.0
    # v=1 weight on sigma_1=0  (E_1=E[1])
    Ev=E[1]; V=(1-1)-(Ev-0-1)*RHO; ang=-THETA*(3.0**(-V))
    cr[0]=math.cos(ang); ci[0]=math.sin(ang)
    for v in range(1,m):
        gv=E[v+1]-E[v]
        N=H+gv+3
        scc=np.zeros(N); scr=np.zeros(N); sci=np.zeros(N)
        for i in range(N):
            if i<=H:
                scc[i]=cc[i]; scr[i]=cr[i]; sci[i]=ci[i]
        for i in range(N-2,-1,-1):
            scc[i]+=scc[i+1]; scr[i]+=scr[i+1]; sci[i]+=sci[i+1]
        ncc=np.zeros(H+1); ncr=np.zeros(H+1); nci=np.zeros(H+1)
        hi=min(H,H+gv-1); Ev1=E[v+1]; S=0.0; Sr=0.0; Si=0.0
        for sp in range(0,hi+1):
            lo=sp-gv+1
            if lo<0: lo=0
            # count mass
            ncc[sp]=scc[lo]; S+=scc[lo]
            # twisted mass (no vertex weight yet) -> store raw suffix
            ncr[sp]=scr[lo]; nci[sp]=sci[lo]
            Sr+=scr[lo]; Si+=sci[lo]
        # now apply vertex weight a_{v+1}(sp) to twisted mass and recompute S_d
        Sr=0.0; Si=0.0
        for sp in range(0,hi+1):
            V=(v+1-1)-(Ev1-sp-1)*RHO; ang=-THETA*(3.0**(-V))
            fr=math.cos(ang); fi=math.sin(ang)
            rr=ncr[sp]*fr - nci[sp]*fi
            ii=ncr[sp]*fi + nci[sp]*fr
            ncr[sp]=rr; nci[sp]=ii
            Sr+=rr; Si+=ii
        if S<=0.0 or (Sr*Sr+Si*Si)<=0.0:
            return -1e300,-1e300,0.0
        inv=1.0/S
        for i in range(H+1): ncc[i]*=inv
        # complex normalize by S_d = Sr + i Si : divide by |Sd|^2 * conj -> *conj(Sd)/|Sd|^2
        mod2=Sr*Sr+Si*Si; nmod=1.0/mod2
        for i in range(H+1):
            xr=ncr[i]; xi=nci[i]
            # (xr+i xi)*(Sr - i Si)/mod2
            ncr[i]=(xr*Sr+xi*Si)*nmod
            nci[i]=(xi*Sr-xr*Si)*nmod
        logC+=math.log(S)
        lDr+=0.5*math.log(mod2)   # log|Sd|
        lDi+=math.atan2(Si,Sr)    # arg Sd
        cc=ncc; cr=ncr; ci=nci
    # Phi = D/C = exp((lDr-logC) + i*lDi)
    return logC,lDr,lDi

def phi_of(k,d,s,Hfac=4.0):
    L=k-1-s; w0=d-2; m=w0
    H=int(Hfac*math.sqrt(m))+8
    logC,lDr,lDi=logC_logD(k,d,L,m,H)
    if logC<-1e200: return None
    re=math.exp(lDr-logC)*math.cos(lDi)
    im=math.exp(lDr-logC)*math.sin(lDi)
    return complex(re,im),L

if __name__=='__main__':
    maxw=int(sys.argv[1]) if len(sys.argv)>1 else 20000
    maxl=int(sys.argv[2]) if len(sys.argv)>2 else 32000
    recs=upper_records(maxw,maxl)
    print("n_records",len(recs),"k range",recs[0][0],recs[-1][0])
    # known L_s from twist_bound_memo table (3-largest fit) for reference
    Ls={3:-0.39633-0.21154j,4:-0.38176-0.24446j,5:-0.35576-0.29842j,
        6:-0.32692-0.34830j,7:-0.29738-0.39323j,8:-0.27009-0.43013j}
    for s in [3,4,5,6,7,8]:
        data=[]
        for (k,d) in recs:
            if k-1-s<=0: continue
            r=phi_of(k,d,s)
            if r is None: continue
            phi,L=r; data.append((k,L,phi))
        if not data: continue
        print(f"\n=== s={s}: {len(data)} pts k {data[0][0]}..{data[-1][0]} ===")
        for k,L,phi in data[-4:]:
            print(f"  k={k} L={L} Phi={phi:.6f}  |Phi-Ls|*L={abs(phi-Ls[s])*L:.3f}")
        # fit Phi = Ls + K/L : use complex least squares on deep half
        deep=[(L,phi) for k,L,phi in data if L>data[-1][1]*0.3]
        n=len(deep)
        # model phi = Ls + K/L + J/L^2 ; solve for K,J given Ls fixed? better fit all
        # Use real+imag stacked LS: unknowns Ls_re,Ls_im,K_re,K_im,J_re,J_im (6)
        A=np.zeros((2*n,6)); yv=np.zeros(2*n)
        for i,(L,phi) in enumerate(deep):
            row=[1,0,1.0/L,0,1.0/(L*L),0]
            A[2*i]=row; yv[2*i]=phi.real
            row=[0,1,0,1.0/L,0,1.0/(L*L)]
            A[2*i+1]=row; yv[2*i+1]=phi.imag
        coef,_,_,_=np.linalg.lstsq(A,yv,rcond=None)
        pred=A@coef; rms=float(np.sqrt(np.mean((yv-pred)**2)))
        Ls_fit=complex(coef[0],coef[1]); K=complex(coef[2],coef[3]); J=complex(coef[4],coef[5])
        print(f"  fit: Ls={Ls_fit:.6f} (ref {Ls[s]:.6f})  K={K:.3f} |K|={abs(K):.3f}  |J|={abs(J):.1f} rms={rms:.2e}")
