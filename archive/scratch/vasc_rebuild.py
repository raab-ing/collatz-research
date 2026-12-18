import numpy as np, math, time
from numba import njit
@njit(cache=True)
def renew_from_samples(samples,dx,xmax):
    # build histogram on dx grid from raw samples, then renewal solve
    nb=int(xmax/dx)
    h=np.zeros(nb)
    for s in samples:
        i=int(s/dx)
        if 0<=i<nb: h[i]+=1.0
    # normalize to density
    tot=h.sum(); f=h/(tot*dx)
    U=np.zeros(nb); om=1.0-dx*f[0]
    jmax=min(nb,int(0.42/dx))
    for i in range(nb):
        if i==0: U[0]=1.0/om; continue
        s=0.0; jm=min(i,jmax)
        for j in range(1,jm+1): s+=U[i-j]*f[j]
        U[i]=(1.0+dx*s)/om
    return U,h
hp=np.load('Hplus_first.npy')
print('samples',len(hp),'mean',hp.mean())
XMAX=170.0; dx=1e-4
t0=time.time();U,h=renew_from_samples(hp,dx,XMAX);print('done %.0fs'%(time.time()-t0))
xs=(np.arange(len(U))+0.5)*dx
EH=hp.mean();cplus=0.582252
# also compute c+ from data? use EH2/(2EH^2)
EH2=(hp**2).mean(); c2=EH2/(2*EH*EH); print('EH=%.6f EH2=%.6f c+=%.6f (vs 0.582252)'%(EH,EH2,c2))
for x in [10,20,50,80,100,120,150,169]:
    i=int(x/dx);print('x=%4d V=%.4f x/EH+c+=%.4f r=%.4f'%(x,U[i],x/EH+cplus,U[i]-x/EH-cplus))
np.savez('slc_Vasc_rebuilt.npz',xs=xs,U=U,dx=dx,hist=h)
