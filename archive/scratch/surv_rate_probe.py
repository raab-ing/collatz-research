import math, numpy as np, time
from numba import njit
RHO = 1.0/math.log2(3.0)

@njit(cache=True)
def surv_series(nmax, rho, x, chk):
    """Return survival P_x(tau>t) at checkpoint times chk (sorted)."""
    dist=np.zeros(nmax+2); dist[0]=1.0
    out=np.zeros(len(chk)); ci=0
    for t in range(1,nmax+1):
        nd=np.zeros(t+2)
        nd[0]=(1-rho)*dist[0]
        nd[1:t+1]=rho*dist[0:t]+(1-rho)*dist[1:t+1]
        b=int(math.floor(t*rho-x))+1
        if b>0: nd[:min(b,t+2)]=0.0
        dist=nd
        if ci<len(chk) and t==chk[ci]:
            out[ci]=dist.sum(); ci+=1
    return out

if __name__=='__main__':
    nmax=120000
    chk=[int(nmax*f) for f in [0.05,0.1,0.2,0.35,0.5,0.7,0.85,1.0]]
    t0=time.time()
    for x in [0.0]:
        s=surv_series(nmax,RHO,x,chk)
        c=math.exp(0.16802)/math.sqrt(math.pi)
        print('x=%.1f  c_pred=%.5f  (%.0fs)'%(x,c,time.time()-t0))
        for t,q in zip(chk,s):
            val=q*math.sqrt(t)
            # relative deviation from c
            print('  n=%6d  q*sqrt(n)=%.6f  dev=%.3e  dev*n^(1/3)=%.3f dev*n^(1/2)=%.3f dev*n=%.3f'%(
                t,val,val-c,(val-c)*t**(1/3),(val-c)*t**0.5,(val-c)*t))
