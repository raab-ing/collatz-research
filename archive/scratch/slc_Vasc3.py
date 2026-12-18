import numpy as np, math, time, sys
from numba import njit

@njit(cache=True)
def renew(hist, dx, xmax, jmaxb):
    nb=int(xmax/dx)
    h=np.zeros(nb); m=min(nb,len(hist)); h[:m]=hist[:m].astype(np.float64)
    h=h/h.sum(); f=h/dx
    U=np.zeros(nb); om=1.0-dx*f[0]; jm=int(jmaxb/dx)
    for i in range(nb):
        if i==0: U[0]=1.0/om; continue
        s=0.0; jmax=min(i,jm)
        for j in range(1,jmax+1): s+=U[i-j]*f[j]
        U[i]=(1.0+dx*s)/om
    return U

h=np.load('Hplus_first.npy')
EH=0.2894359255105862
for dx in [0.001,0.0005,0.0002]:
    nb=int(0.42/dx); hist=np.zeros(nb)
    idx=np.floor(h/dx).astype(int)
    for ii in idx:
        if 0<=ii<nb: hist[ii]+=1
    hist=hist/hist.sum()
    XMAX=80.0
    U=renew(hist,dx,XMAX,0.40)
    xs=(np.arange(len(U))+0.5)*dx
    out=[]
    for xx in [20,40,60,79]:
        i=min(int(xx/dx),len(U)-1); out.append('x%d:V-x/E=%.4f'%(xx,U[i]-xx/EH))
    print('dx=%.4f  '%dx+'  '.join(out))
