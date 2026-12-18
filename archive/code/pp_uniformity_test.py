# -*- coding: utf-8 -*-
"""pp_uniformity_test.py — the decisive architecture test.
Forward products of deformed companion matrices M_H(z)...M_1(z).
The parametric-PP theorem predicts projective convergence to the dominant
eigendirection of M_inf(z), uniformly in z on compacts avoiding maxmod ties.
Measure: convergence rate of the product direction vs H, as z approaches z0
along the real axis from below. If rates degrade near z0, PP2b needs care;
if uniform, architecture empirically solid."""
import numpy as np
from mpmath import mp, mpf, mpc, pi, exp, power
mp.dps=50

def twist(H):
    return complex(exp(mpc(0,-2*pi*power(mpf(2),mpf(-H)/mpf(12))/27)))

def companion(zval,H,deformed=True):
    M=np.zeros((19,19),dtype=complex)
    a=twist(H-7) if deformed else 1.0
    M[0,11]=1.0/zval
    M[0,18]=-a
    for r in range(1,19):
        M[r,r-1]=1.0
    return M

def dominant_dir(zval):
    M=companion(zval,10**9,deformed=False)  # a->1 at infinity
    w,v=np.linalg.eig(M)
    i=np.argmax(np.abs(w))
    x=v[:,i]; x=x/x[np.argmax(np.abs(x))]
    return x,w[i]

def product_convergence(zval,Hmax=300,deformed=True):
    # track direction of M_H...M_1 e0 normalized, compare with dominant eigen direction
    xd,lam=dominant_dir(zval)
    x=np.zeros(19); x[0]=1.0
    conv=[]
    for H in range(1,Hmax+1):
        x=companion(zval,H,deformed)@x
        n=np.abs(x).max()
        if n>0: x=x/n
        if H%25==0:
            # projective distance to dominant direction
            d=min(np.abs(x-xd*np.exp(1j*th)).max() for th in [0])  # rough — gauge-fixed below
            # better: normalize both at same entry
            xd2=xd/xd[np.argmax(np.abs(xd))]
            x2=x/x[np.argmax(np.abs(x))]
            conv.append((H,np.abs(x2-xd2).max()))
    return conv,lam

if __name__=='__main__':
    mp.pretty=False
    ustar=(mpf(12)/7)**(mpf(1)/19)
    z0=float(12/(19*ustar**7))
    print('uniformity test — projective distance from product direction to')
    print('dominant eigendirection of M_inf(z), undeformed then deformed:')
    for fac in [0.8,0.95,0.99,0.999]:
        zval=z0*fac
        conv,lam=product_convergence(zval,150,deformed=True)
        tail=conv[-1][1]
        print(f'  z/z0={fac}: deformed   dist@H=150 {tail:.3e}   (dominant |lam|={abs(lam):.4f})')
        conv2,_=product_convergence(zval,150,deformed=False)
        print(f'  z/z0={fac}: undeformed dist@H=150 {conv2[-1][1]:.3e}')
