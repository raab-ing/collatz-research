# -*- coding: utf-8 -*-
"""kernel_roots.py — robust solver for ALL 19 roots of kernel u^12 - z u^19 - z = 0.
polyroots fails on the sparse structure; use Newton from the two exact seed families:
  small: u ~ z^(1/12) * 12th roots of unity  (balance u^12 ~ z)
  large: u ~ z^(-1/7) * 7th roots of unity   (balance z u^7 ~ 1)
Validated by residuals."""
from mpmath import mp, mpf, mpc, exp, pi

def newton_kernel(z,u,tol=None):
    if tol is None: tol=mpf(10)**(-(mp.dps-15))
    for it in range(300):
        f=u**12-z*u**19-z
        fp=12*u**11-19*z*u**18
        du=f/fp; u=u-du
        if abs(du)<tol: break
    return u

def all_roots(z):
    out=[]
    # small family seeds
    s=abs(z)**(mpf(1)/12)
    for j in range(12):
        ang=(mp.arg(z)+2*pi*j)/12
        u0=s*exp(mpc(0,ang))
        out.append(newton_kernel(z,u0))
    # large family seeds: u^7 ~ 1/z
    s2=abs(1/z)**(mpf(1)/7)
    for j in range(7):
        ang=(-mp.arg(z)+2*pi*j)/7
        u0=s2*exp(mpc(0,ang))
        out.append(newton_kernel(z,u0))
    return out

def validate(z,rs):
    res=max(abs(r**12-z*r**19-z) for r in rs)
    return res

if __name__=='__main__':
    mp.dps=80
    ustar=(mpf(12)/7)**(mpf(1)/19)
    z0=12/(19*ustar**7)
    rs=all_roots(z0)
    print(f'residual max: {mp.nstr(validate(z0,rs),4)}')
    ms=sorted([(abs(r),mp.arg(r)/pi,r) for r in rs],key=lambda t:t[0])
    print(f'all 19 roots at z0 (u*={mp.nstr(ustar,10)}):')
    for i,(m,a,r) in enumerate(ms):
        d=abs(r-ustar)
        tag=''
        if d<mpf('1e-6'): tag=' <== coalescence root at u*'
        print(f'  {i:2d}: |u|={mp.nstr(m,12)} arg/pi={mp.nstr(a,7)}{tag}')
