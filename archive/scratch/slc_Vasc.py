"""Compute V_asc(x) (renewal fn of ascending ladder heights) to large x via
renewal equation, in numba.  Uses hist from ladder_asc.npz (dx=2e-4).
We solve on the SAME dx grid but only need x up to XMAX.
U[i] = (1 + dx*sum_{j=1}^{i} U[i-j] f[j])/(1 - dx f[0])  -- build_V recurrence.
f[j] = hist[j]/(dx*Htot) density.
"""
import numpy as np, math, time, sys
from numba import njit

@njit(cache=True)
def renew(hist, dx, xmax):
    nb=int(xmax/dx)
    h=np.zeros(nb); m=min(nb,len(hist)); h[:m]=hist[:m].astype(np.float64)
    h=h/h.sum()
    f=h/dx
    U=np.zeros(nb)
    one_minus=1.0-dx*f[0]
    for i in range(nb):
        if i==0:
            U[0]=1.0/one_minus; continue
        # sum_{j=1}^{i} U[i-j] f[j]  = dot(U[i-1::-1], f[1:i+1])
        s=0.0
        # f nonzero only up to support ~0.37 -> jmax
        jmax=min(i, int(0.40/dx))
        for j in range(1,jmax+1):
            s+=U[i-j]*f[j]
        U[i]=(1.0+dx*s)/one_minus
    return U

if __name__=='__main__':
    z=np.load('ladder_asc.npz'); hist=z['hist']; dx=float(z['dx'])
    XMAX=float(sys.argv[1]) if len(sys.argv)>1 else 300.0
    import sys
    t0=time.time()
    U=renew(hist,dx,XMAX)
    print('done %.1fs nb=%d'%(time.time()-t0,len(U)))
    xs=(np.arange(len(U))+0.5)*dx
    EH=0.2894359255105862
    np.savez('slc_Vasc_big.npz',xs=xs,U=U,dx=dx)
    for xx in [20,30,50,80,120,160,200,250,299]:
        i=int(xx/dx); print('x=%6.1f V=%9.4f V-x/E=%8.5f'%(xx,U[i],U[i]-xx/EH))
