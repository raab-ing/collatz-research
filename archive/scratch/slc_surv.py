import numpy as np, math, time
from numba import njit
RHO=math.log(2)/math.log(3)
@njit(cache=True)
def minw_arr(nmax):
    mw=np.zeros(nmax+1,np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw
@njit(cache=True)
def run(nmax, chk):
    mw=minw_arr(nmax); W=nmax+2
    d=np.zeros(W); d[0]=1.0; nd=np.zeros(W)
    out=np.zeros(len(chk)); ci=0
    for t in range(1,nmax+1):
        mm=mw[t]; mprev=mw[t-1] if t-1>=1 else 0
        for w in range(0,t+2): nd[w]=0.0
        for w in range(mprev,t):
            cw=d[w]
            if cw==0.0: continue
            if w>=mm: nd[w]+=cw*(1.0-RHO)
            if w+1>=mm and w+1<=t+1: nd[w+1]+=cw*RHO
        d,nd=nd,d
        if ci<len(chk) and t==chk[ci]:
            out[ci]=d.sum(); ci+=1
    return out
chk=np.array(sorted(set(list(range(800,64000,800))+[64000])),np.int64)
A=run(int(chk[-1]),chk)
np.savez('slc_surv.npz',chk=chk,A=A)
# fit A = c_s m^-1/2 (1 + s1 m^-1/2 + s2 m^-1): A*sqrt(m)=c_s(1+s1/sqrt(m)+s2/m)
m=chk.astype(float); y=A*np.sqrt(m)
x=1/np.sqrt(m)
X=np.vstack([np.ones_like(x),x,x**2]).T; c,_,_,_=np.linalg.lstsq(X,y,rcond=None)
print('survival: c_s=%.5f s1=%.5f s2=%.4f'%(c[0],c[1]/c[0],c[2]/c[0]))
print('expected c_s=e^h0/sqrt(pi)=%.5f'%(math.exp(0.16802)/math.sqrt(math.pi)))
# also just two-term
X2=np.vstack([np.ones_like(x),x]).T;c2,_,_,_=np.linalg.lstsq(X2,y,rcond=None)
print('two-term: c_s=%.5f s1=%.5f'%(c2[0],c2[1]/c2[0]))
