"""sig_Uexpansion.py — compute U(L) = C(L,w0)/binom(L,w0) * L  for records,
via a NORMALIZED sigma-chain DP (tracks log C, no overflow).

C(L,w0) = # sigma-paths sigma_1=0, sigma_{v+1} in [0, sigma_v+g_v-1], v=1..m-1,
m=w0=d-2.  (Lemma BC: rational=irrational boundary for L<=k.)

U = L*C/binom(L,w0) is the bridge-survival profile; empirically U = U_inf + a/L
(+ higher).  We fit U = U_inf + a/L + b/L^2 + c*log(L)/L  to detect:
  - clean 1/L (gamma=1 for C)
  - a log(L)/L term (would signal the null-recurrent log correction)
  - the size of the O(1/L) coefficient a (=> the renewal-equation source).
"""
import math, sys
import numpy as np
from numba import njit

RHO = math.log(2)/math.log(3)
ALPHA = 1.0/RHO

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
def logC_sigma(k,d,L,m,H):
    """Normalized DP -> log C.  f normalized to sum 1 each step; accumulate log S_v."""
    E=np.zeros(m+1,dtype=np.int64)
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E[v]=min(Dv,L)
    f=np.zeros(H+1); f[0]=1.0
    logC=0.0
    for v in range(1,m):
        gv=E[v+1]-E[v]
        # suffix sums of f over sigma (0..H); need up to index H+gv
        N=H+gv+3
        suff=np.zeros(N)
        # suff[i]=sum_{j>=i} f[j]  (f zero beyond H)
        # build by scanning sigma desc; f only nonzero <=H
        run=0.0
        for i in range(N-1,-1,-1):
            if i<=H: run+=f[i]
            suff[i]=run
        nf=np.zeros(H+1)
        hi=min(H,H+gv-1)
        S=0.0
        for sp in range(0,hi+1):
            lo=sp-gv+1
            if lo<0: lo=0
            val=suff[lo]
            nf[sp]=val; S+=val
        if S<=0.0:
            return -1e300,0.0
        # normalize
        inv=1.0/S
        for i in range(H+1): nf[i]*=inv
        logC+=math.log(S)
        f=nf
    # final mass = sum f =1 (normalized); but true C = prod S_v, and the LAST
    # step's S is included.  However sigma_m is a FREE endpoint (sum over sp),
    # and the DP above ends after v=m-1 producing f at index m.  C=sum f_m.
    # Our normalization made sum f=1, so logC = sum log S_v is exact for C.
    return logC,1.0

def logbinom(n,k):
    return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)

def compute_U(k,d,s,Hfac=4.0):
    L=k-1-s; w0=d-2; m=w0
    H=int(Hfac*math.sqrt(m))+8
    logC,_=logC_sigma(k,d,L,m,H)
    if logC<-1e200: return None
    # U = L*C/binom = L*exp(logC - logbinom(L,w0))
    lb=logbinom(L,w0)
    return L*math.exp(logC-lb), L, w0, m

if __name__=='__main__':
    maxw=int(sys.argv[1]) if len(sys.argv)>1 else 30000
    maxl=int(sys.argv[2]) if len(sys.argv)>2 else 50000
    recs=upper_records(maxw,maxl)
    print("n_records",len(recs),"k range",recs[0][0],recs[-1][0])
    # s=3,4,5
    for s in [3,4,5]:
        data=[]
        for (k,d) in recs:
            if k-1-s<=0: continue
            r=compute_U(k,d,s)
            if r is None: continue
            U,L,w0,m=r
            data.append((k,L,U))
        print(f"\n=== s={s}: {len(data)} pts, k {data[0][0]}..{data[-1][0]} ===")
        # print a few
        for k,L,U in data[-8:]:
            print(f"  k={k} L={L} U={U:.8f}  U*L? ")
        # fit U = Uinf + a/L + b/L^2 + c logL/L  (least squares on 1/L powers)
        # use deep half for asymptotic
        deep=[(L,U) for k,L,U in data if L>data[-1][1]*0.3]
        n=len(deep)
        # design matrix columns: 1, 1/L, 1/L^2, log(L)/L
        A=np.zeros((n,4)); yv=np.zeros(n)
        for i,(L,U) in enumerate(deep):
            A[i]=[1.0,1.0/L,1.0/(L*L),math.log(L)/L]
            yv[i]=U
        coef,res,rank,sv=np.linalg.lstsq(A,yv,rcond=None)
        pred=A@coef
        rms=float(np.sqrt(np.mean((yv-pred)**2)))
        # also 3-param without log
        A3=A[:,:3]; c3,_,_,_=np.linalg.lstsq(A3,yv,rcond=None)
        r3=float(np.sqrt(np.mean((yv-A3@c3)**2)))
        print(f"  4-param fit: Uinf={coef[0]:.6f} a={coef[1]:.4f} b={coef[2]:.2f} clog={coef[3]:.4f} rms={rms:.2e}")
        print(f"  3-param fit: Uinf={c3[0]:.6f} a={c3[1]:.4f} b={c3[2]:.2f} rms={r3:.2e}")
