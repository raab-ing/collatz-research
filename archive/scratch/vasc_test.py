import numpy as np, math, time
from numba import njit
@njit(cache=True)
def renew(hist,dx,xmax):
    nb=int(xmax/dx); h=np.zeros(nb); m=min(nb,len(hist)); h[:m]=hist[:m].astype(np.float64); h=h/h.sum()
    f=h/dx; U=np.zeros(nb); om=1.0-dx*f[0]
    jmax=min(nb,int(0.42/dx))
    for i in range(nb):
        if i==0: U[0]=1.0/om; continue
        s=0.0; jm=min(i,jmax)
        for j in range(1,jm+1): s+=U[i-j]*f[j]
        U[i]=(1.0+dx*s)/om
    return U
z=np.load('ladder_asc.npz'); print('ladder_asc keys',list(z.keys()),'dx=',z['dx'])
hist=z['hist'].astype(np.float64); dx0=float(z['dx'])
# hist is on dx0 grid; for finer dx we need to re-bin? hist already binned at dx0.
# Instead test same hist (dx0=2e-4) but check if drift ~ dx by comparing recurrence variant.
# Alternative: check sensitivity - use cumulative (CDF) form of renewal eq.
# Renewal: U(x)=1+int_0^x U(x-t)f(t)dt. Discrete: U_i=1+dx*sum_{j}U_{i-j}f_j (j>=1) approx.
# Our recurrence uses f[j] with j>=1 and /(1-dx f[0]) -- the f[0] self-loop handled.
# Try WITHOUT the /(1-dx f0) correction and with j starting 0:
@njit(cache=True)
def renew2(hist,dx,xmax):
    nb=int(xmax/dx); h=np.zeros(nb); m=min(nb,len(hist)); h[:m]=hist[:m].astype(np.float64); h=h/h.sum()
    f=h/dx; U=np.zeros(nb)
    jmax=min(nb,int(0.42/dx))
    for i in range(nb):
        s=0.0; jm=min(i,jmax)
        for j in range(0,jm+1): s+=U[i-j]*f[j]
        U[i]=1.0+dx*s
    return U
EH=0.2894359255105862;cplus=0.582252
for xmax in [60.0,120.0]:
    U1=renew(hist,dx0,xmax); U2=renew2(hist,dx0,xmax)
    xs=(np.arange(len(U1))+0.5)*dx0
    for x in [20.0,50.0,100.0]:
        if x<xmax:
            i=int(x/dx0)
            print('x=%5.1f r1=%.4f r2=%.4f'%(x,U1[i]-x/EH-cplus,U2[i]-x/EH-cplus))
