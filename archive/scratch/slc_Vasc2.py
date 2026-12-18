import numpy as np, math, time
from numba import njit

@njit(cache=True)
def renew(hist, dx, xmax, jmaxb):
    nb=int(xmax/dx)
    h=np.zeros(nb); m=min(nb,len(hist)); h[:m]=hist[:m].astype(np.float64)
    # h is mass per bin (sums ~1); density f=h/dx
    h=h/h.sum()
    f=h/dx
    U=np.zeros(nb)
    om=1.0-dx*f[0]
    jmax=int(jmaxb/dx)
    for i in range(nb):
        if i==0:
            U[0]=1.0/om; continue
        s=0.0
        jm=min(i,jmax)
        for j in range(1,jm+1):
            s+=U[i-j]*f[j]
        U[i]=(1.0+dx*s)/om
    return U

if __name__=='__main__':
    h=np.load('Hplus_first.npy')
    dx=0.0002
    nb=int(0.42/dx)
    hist=np.zeros(nb)
    idx=np.floor(h/dx).astype(int)
    for ii in idx:
        if 0<=ii<nb: hist[ii]+=1
    hist=hist/hist.sum()   # mass per bin
    print('hist mass sum',hist.sum(),'mean',np.sum((np.arange(nb)+0.5)*dx*hist))
    XMAX=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 250.0
    t0=time.time()
    U=renew(hist,dx,XMAX,0.40)
    print('renew done %.1fs'%(time.time()-t0))
    xs=(np.arange(len(U))+0.5)*dx
    EH=0.2894359255105862
    np.savez('slc_Vasc_hp.npz',xs=xs,U=U,dx=dx)
    # validate vs V_tab x<=18
    Vd=np.load('V_renewal_grid.npy'); xt,Vt=Vd[0],Vd[1]
    for xx in [1,2,4,8,12,16,17.9]:
        a=float(np.interp(xx,xt,Vt)); b=float(np.interp(xx,xs,U))
        print('x=%5.1f Vtab=%.4f Vnew=%.4f diff=%.5f'%(xx,a,b,b-a))
    for xx in [20,30,50,80,120,160,200,249]:
        i=min(int(xx/dx),len(U)-1); print('x=%6.1f V=%9.4f V-x/E=%8.5f'%(xx,U[i],U[i]-xx/EH))
