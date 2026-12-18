import numpy as np, math
from numba import njit
@njit(cache=True)
def mc(npaths, p):
    rho=1.0/math.log(3.0)  # unused
    H=np.empty(npaths); T=np.empty(npaths,dtype=np.int64)
    a=1.0-p; b=p
    for i in range(npaths):
        S=0.0; t=0; j=0
        # simulate increments: +a w.p. p, -b w.p. 1-p ; S_t=j - t*p equivalently
        # use j-coordinate: S_t = j_t - t*p ; alive while S_t<=0 i.e. j<=floor(t p)
        while True:
            t+=1
            if np.random.random()<p: j+=1
            # S_t = j - t*p ; crossed if >0
            if j - t*p > 0:
                H[i]=j - t*p; T[i]=t; break
    return H,T
p=1.0/math.log2(3.0)
H,T=mc(2000000,p)
print('N',len(H),'mean H=%.8f'%H.mean(),'E[H2]=%.8f'%np.mean(H*H))
print('delta=%.8f'%(np.mean(H*H)/(2*H.mean())))
print('mean T=%.1f median T=%d max T=%d'%(T.mean(),np.median(T),T.max()))
print('frac T>100000:',(T>100000).mean())
np.save('audit_mc_H.npy',H); np.save('audit_mc_T.npy',T)
