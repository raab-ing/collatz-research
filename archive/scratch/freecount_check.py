import math, numpy as np, sys
from numba import njit
RHO = math.log(2)/math.log(3)
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2
@njit(cache=True)
def pinned_dp_all(L, MU, RHO):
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
print('L    ballotWordCount/mu^L * L^1.5   (-> const = meander prefactor)')
for L in [250,500,1000,2000,4000,8000]:
    dp=pinned_dp_all(L,MU,RHO)
    print('%5d   %.6f'%(L, dp.sum()*(L**1.5)))
