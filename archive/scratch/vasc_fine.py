import numpy as np, math, time
from numba import njit
@njit(cache=True)
def renew(hist_src,dx_src,dx_fine,xmax):
    # re-bin hist_src (on dx_src) onto dx_fine grid by linear interpolation of density
    nb=int(xmax/dx_fine)
    h=np.zeros(nb)
    ns=int(len(hist_src)*dx_src/dx_fine)+2
    # simpler: evaluate density at fine bin centers by nearest/linear from coarse hist
    # coarse hist[j] ~ mass in [j*dx_src,(j+1)*dx_src); density ~ hist/(dx_src*sum)
    # build fine hist by distributing each coarse bin uniformly
    tot=hist_src.sum()
    for j in range(len(hist_src)):
        if hist_src[j]==0: continue
        c0=j*dx_src; w=hist_src[j]/tot  # mass in [c0,c0+dx_src)
        # spread uniformly over fine bins overlapping [c0,c0+dx_src)
        a=int(c0/dx_fine); b=int((c0+dx_src)/dx_fine)+1
        for i in range(a,min(b,nb)):
            lo=max(c0,i*dx_fine); hi=min(c0+dx_src,(i+1)*dx_fine)
            h[i]+= w*(hi-lo)/dx_src
    # normalize h to density f=h/dx_fine
    f=h/dx_fine
    U=np.zeros(nb); om=1.0-dx_fine*f[0]
    jmax=min(nb,int(0.42/dx_fine))
    for i in range(nb):
        if i==0: U[0]=1.0/om; continue
        s=0.0; jm=min(i,jmax)
        for j in range(1,jm+1): s+=U[i-j]*f[j]
        U[i]=(1.0+dx_fine*s)/om
    return U
z=np.load('ladder_asc.npz');hist=z['hist'].astype(np.float64);dx0=float(z['dx'])
XMAX=170.0
for dxf in [1e-4]:
    t0=time.time();U=renew(hist,dx0,dxf,XMAX);print('dx=%.1e done %.0fs'%(dxf,time.time()-t0))
    xs=(np.arange(len(U))+0.5)*dxf
    EH=0.2894359255105862;cplus=0.582252
    for x in [20,50,80,100,120,150,169]:
        i=int(x/dxf);print('x=%4d V=%.4f r=%.4f'%(x,U[i],U[i]-x/EH-cplus))
    np.savez('slc_Vasc_fine.npz',xs=xs,U=U,dx=dxf)
