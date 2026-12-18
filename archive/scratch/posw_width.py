"""Check weight-distribution width vs pos*rho center, float64, small Ltarget.
Validates that a +-3400 window captures all mass."""
import math, numpy as np
from numba import njit
LN2=math.log(2.0); LN3=math.log(3.0); TWOPI=2*math.pi
ALPHA=math.log2(3.0)
@njit(cache=True)
def widthcheck(Ltarget):
    maxw=Ltarget+2
    cnt=np.zeros(maxw+1); ncnt=np.zeros(maxw+1)
    cnt[0]=1.0
    for pos in range(0,Ltarget):
        npos=pos+1
        mw=int(npos/ALPHA)+1
        ncnt[:]=0.0
        for w in range(0,min(maxw-1,npos)+1):
            c=cnt[w]
            if c==0.0: continue
            if w>=mw: ncnt[w]+=c
            nw=w+1
            if nw<=maxw and nw>=mw: ncnt[nw]+=c
        tot=ncnt.sum()
        if tot==0: return (-1,-1,-1.0)
        cnt=ncnt/tot
    # report w range containing 1-1e-12 of mass, and max w with cnt>1e-15
    csum=0.0; wmin=-1; wmax=-1
    for w in range(maxw+1):
        if cnt[w]>1e-15:
            if wmin<0: wmin=w
            wmax=w
    return (wmin,wmax,float((wmax-wmin)/2))
for L in [20000,60000,120000]:
    print(L, widthcheck(L), ' center~',L/ALPHA)
