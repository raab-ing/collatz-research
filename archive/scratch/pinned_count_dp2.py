"""C(L,w0)/mu^L * L^{3/2} at FIXED clearance x_L = w0 - L*rho.
w0 = round(L*rho + x).  Expect -> const * V(x_L) * gaussian(0) ~ const*V(x)."""
import math, numpy as np
from numba import njit
RHO = math.log(2)/math.log(3)
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2

@njit(cache=True)
def pinned_dp_all(L, MU, RHO):
    # return full dp row at time L (dp[w]=C(L,w)/mu^L)
    dp = np.zeros(L+2); dp[0]=1.0
    for t in range(1,L+1):
        nd=np.zeros(L+2); thr=int(math.floor(t*RHO))+1
        for wp in range(thr,t+1):
            s=0.0
            if wp<=t-1: s+=dp[wp]
            s+=dp[wp-1]
            nd[wp]=s/MU
        dp=nd
    return dp

if __name__=='__main__':
    xs_targets=[0.5,1.0,1.5,2.0,2.5,3.0]
    # collect (L, C*L^1.5/mu^L) at each fixed x
    data={x:[] for x in xs_targets}
    for L in [400,800,1600,3200,6400]:
        dp=pinned_dp_all(L,MU,RHO)
        lr=L*RHO
        for x in xs_targets:
            w0=int(round(lr+x))
            if 0<=w0<len(dp):
                # actual clearance
                xa=w0-lr
                data[x].append((L,xa,dp[w0]*(L**1.5)))
    for x in xs_targets:
        print('target x=%.1f:'%x)
        for L,xa,val in data[x]:
            print('   L=%5d  x_L=%.3f  C*L^1.5/mu^L=%.4f'%(L,xa,val))

def freecount_check():
    print('L    ballotWordCount/mu^L * L^1.5   (should -> const)')
    for L in [250,500,1000,2000,4000,8000]:
        dp=pinned_dp_all(L,MU,RHO)
        tot=dp.sum()
        print('%5d   %.5f'%(L, tot*(L**1.5)))
