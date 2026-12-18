"""G_0(x) profile: Q(L,w0)=C(L,w0)*L^{3/2}/mu^L as function of clearance x=w0-L*rho.
Use irrational boundary w>t*rho (Lemma BC = rational at records). pinned_row gives all w.
Check smoothness in x and L-independence (collapse onto one curve).
"""
import math, numpy as np
from numba import njit

RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU=2.0**H2

@njit(cache=True)
def pinned_row(L,MU,RHO):
    dp=np.zeros(L+2);dp[0]=1.0
    for t in range(1,L+1):
        nd=np.zeros(L+2);thr=int(math.floor(t*RHO))+1
        for wp in range(thr,t+1):
            s=0.0
            if wp<=t-1:s+=dp[wp]
            if wp-1>=0:s+=dp[wp-1]
            nd[wp]=s/MU
        dp=nd
    return dp

# for a few L, scan w0 near L*rho + offset, record Q vs x_L=w0-L*rho
for L in [2000,4000,8000]:
    dp=pinned_row(L,MU,RHO)
    base=int(math.floor(L*RHO))
    pts=[]
    for w0 in range(base-2,base+8):
        if 0<=w0<len(dp) and dp[w0]>0:
            x=w0-L*RHO
            Q=dp[w0]*(L**1.5)
            pts.append((x,Q))
    print(f'=== L={L} ===')
    for x,Q in pts: print(f'  x={x:+.3f}  Q={Q:.5f}')
