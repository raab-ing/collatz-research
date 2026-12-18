#!/usr/bin/env python3
"""Replay the exact reserve improvement at the pinned §230 geometry."""
from fractions import Fraction as F
import json


def log_bounds(x, n):
    z = (x-1)/(x+1)
    lo = 2*sum(z**(2*i+1)/(2*i+1) for i in range(n))
    return lo, lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def certificate():
    ell, k = 1235034936, 450073607137
    Q = (k-3)*ell-k
    delta = F(2086101827610120548815, 604462909807314587353088)
    assert log_bounds(F(3), 20)[0] > F(109861228,10**8)
    x = delta*F(109861228,10**8)
    U = 1/(1+x+x*x/2+x*x*x/6)
    rho = F(3**67,4900000000*2**74)
    selector = F(54254,10**7)
    assert rho>1 and rho*(rho-U)>selector
    scale_old,scale_new=F(539,50000),2*selector
    assert scale_new-scale_old==F(177,2500000)
    a,b=log_bounds(F(2),96)
    c,d=log_bounds(F(3,2),96)
    lo,hi=1+c/b,1+d/a
    qfloor=881011911366453528723
    assert Q*lo-qfloor>F(301,1000) and Q*hi-qfloor<1
    assert 2**301*2000**1000 >2463**1000
    R=k-3+qfloor
    assert R==881011911816527135857
    assert F(3,2)*F(2463,2000)-F(923,500)==F(1,800)
    assert R>=10
    m=F(442150,10**20)
    ann=F(1057,1024)*2**110*F(900,28*489**2)*m*m
    assert ann>F(88,25) and 85*F(88,25)*F(923,500)>552
    assert 552*32768<2**25
    return dict(k=k,ell=ell,Q_prime=Q,Q_prime_floor=qfloor,R_prime=R,
                selector_lower=str(selector),old_H_scale=str(scale_old),
                new_H_scale=str(scale_new),H_scale_improvement=str(scale_new-scale_old),
                retained_seed_coefficient="923/500",count_numerator=552)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
