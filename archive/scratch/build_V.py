"""Build renewal function U(x) from ladder-height histogram; compare R(x)=P*sqrt(n)/U(x).

U(x) = sum_{k>=0} F^{*k}(x), renewal equation U = 1 + U*f (U(0)=1).
Discretized on grid dx like c_table.py:
  U[i] = (1 + dx * sum_{j=1}^{i} U[i-j] f[j]) / (1 - dx f[0])
where f[j] = hist[j]/(dx*Htot) density, Htot=sum(hist) (renormalize option).
"""
import numpy as np, math, sys, glob, re

def build_U(hist, dx, xmax, renorm=True):
    nb=int(xmax/dx)
    h=np.zeros(nb); m=min(nb,len(hist)); h[:m]=hist[:m].astype(float)
    if renorm: h=h/h.sum()
    f=h/dx                      # density per unit x
    U=np.zeros(nb)
    for i in range(nb):
        if i==0:
            U[0]=1.0/(1.0-dx*f[0]); continue
        U[i]=(1.0+dx*np.dot(U[i-1::-1],f[1:i+1]))/(1.0-dx*f[0])
    xs=(np.arange(nb)+0.5)*dx
    return xs,U

if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'desc'
    z=np.load(f'scratch/ladder_{which}.npz')
    hist=z['hist']; dx=float(z['dx']); T=int(z['T'])
    print(f'{which}: T={T} absorbed={z["absorbed"]:.5f} hist_sum={hist.sum():.5f} dx={dx}')
    xs,U=build_U(hist,dx,4.0)
    # implied slope at large x
    print('U(0.1..3.0):', ' '.join(f'{x}:{float(np.interp(x,xs,U)):.3f}' for x in [0.1,0.5,1.0,2.0,3.0]))
    print('U slope ~', float(np.interp(3.9,xs,U)-np.interp(3.0,xs,U))/0.9)
    np.savez(f'scratch/V_{which}.npz',xs=xs,U=U,dx=dx)
    # compare with tabulated V
    Vd=np.load('scratch/V_renewal_grid.npy'); xt,Vt=Vd[0],Vd[1]
    for x in [0.1,0.3,0.5,0.7,1.0,1.5,2.0,2.5,3.0]:
        print(f'x={x}: U_{which}={float(np.interp(x,xs,U)):.4f}  V_tab={float(np.interp(x,xt,Vt)):.4f}')
