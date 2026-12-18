"""Clean killed pinned DP: q_n(0,z) and q~_n(0,z)=E[e^{-it B} 1{tau>n,S_n=z}].
Walk S_t = j_t - t*rho, j_t up-count, j->j stay (1-rho), j->j+1 up (rho).
Survival S_t>0 i.e. j_t > t*rho  =>  j_t >= floor(t*rho)+1.
Twist at DEPARTURE state (t,j): V = S_t = j - t*rho ; a=exp(-i*theta*3^{-V}).
Returns full dist rows so we can read pinned endpoints j_n.
"""
import numpy as np, math
from numba import njit

RHO = 1.0/math.log2(3.0)
SIG2 = RHO*(1-RHO); SIG=math.sqrt(SIG2)
TH = math.pi/18.0
LN3=math.log(3.0)

@njit(cache=True)
def minw(n):
    mw=np.zeros(n+1,np.int64); w=0
    for t in range(1,n+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw

@njit(cache=True)
def dp(n):
    """returns plain[n,j] real and twist[n,j] complex pinned masses (unnormalized)."""
    mw=minw(n)
    W=n+1
    cp=np.zeros(W); cr=np.zeros(W); ci=np.zeros(W)   # current: count, twist-re, twist-im
    np_=np.zeros(W); nr=np.zeros(W); ni=np.zeros(W)
    cp[0]=1.0; cr[0]=1.0
    P=np.zeros((n+1,W)); Pr=np.zeros((n+1,W)); Pi=np.zeros((n+1,W))
    P[0,0]=1.0; Pr[0,0]=1.0
    for t in range(1,n+1):
        mm=mw[t]
        for j in range(W): np_[j]=0.0; nr[j]=0.0; ni[j]=0.0
        tr=t-1; rhor=RHO; omr=1.0-RHO
        for j in range(0,t):   # j_t in [0,t]; states j<jmax survive check
            cw=cp[j]
            if cw==0.0: continue
            # departure height V = j - (t-1)*rho  (state at time t-1)
            V=j-(t-1)*RHO
            # twist factor (departure)
            if V>=25.0: fr=1.0; fi=0.0
            else:
                ang=-TH*math.exp(-(V)*LN3) if V>0 else -TH*math.exp(-(V)*LN3)
                # 3^{-V}=exp(-V ln3); for V possibly <=0 use exp(-V ln3) still fine (huge) -> but alive V>0
                fr=math.cos(ang); fi=math.sin(ang)
            # stay -> j (prob 1-rho), up -> j+1 (prob rho); new time t survival j'>=mw[t]
            # stay
            if j>=mm:
                np_[j]+=cw*omr
                nr[j]+= (cr[j]*fr-ci[j]*fi)*omr
                ni[j]+= (cr[j]*fi+ci[j]*fr)*omr
            # up
            if j+1<=t and (j+1)>=mm:
                np_[j+1]+=cw*rhor
                nr[j+1]+= (cr[j]*fr-ci[j]*fi)*rhor
                ni[j+1]+= (cr[j]*fi+ci[j]*fr)*rhor
        # swap
        for j in range(W): cp[j]=np_[j]; cr[j]=nr[j]; ci[j]=ni[j]
        for j in range(W): P[t,j]=cp[j]; Pr[t,j]=cr[j]; Pi[t,j]=ci[j]
    return P,Pr,Pi

if __name__=='__main__':
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 800
    P,Pr,Pi=dp(n)
    # survival check: sum_j P[n,j] should be P(tau>n)
    print("n=%d  P(tau>n)=%.3e"%(n,P[n].sum()))
    sq=math.sqrt(n)
    print(" zeta   j_n        q_n          q~_n         g=q~/q")
    for zeta in [0.5,0.75,1.0,1.25,1.5,1.75,2.0]:
        z=zeta*SIG*sq
        jn=int(round(n*RHO+z))
        if jn<0 or jn>n: continue
        qn=P[n,jn]; qnr=Pr[n,jn]; qni=Pi[n,jn]
        qn_c=complex(qnr,qni)
        if qn<=0: print("  zeta=%+.2f jn=%d  qn=0"%(zeta,jn)); continue
        g=qn_c/qn
        print("  zeta=%+.2f jn=%d  qn=%.3e  g=%.5f%+.5fi |g|=%.4f"%(zeta,jn,qn,g.real,g.imag,abs(g)))
