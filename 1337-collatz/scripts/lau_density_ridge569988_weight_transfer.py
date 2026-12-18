#!/usr/bin/env python3
"""Exact transfer of the 569.988B reserve and terminal mass to the census."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    width, k = 1235030000, 450208492557
    q = (k-2)*width-k
    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    r0 = floor(q*lo)
    assert r0 == floor(q*hi) == 881272425278038006724
    assert q*lo-r0 > F(225, 1000)
    assert 2**225*1000**1000 > 1168**1000
    assert floor(k*lo) == floor(k*hi) == 713563578209

    # §234's verified post-debit selector margin exceeds 1/1000.
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(109861228, 10**11)
    u = 1/(1+x+x*x/2+x**3/6)
    rho = F(3**67, 4900000000*2**74)
    assert rho > 1 and rho*(rho-u) > F(273,100000)

    # These directed terms and h=113 are specific to §234's profile.
    m = F(998469,10**21)
    assert F(998470,10**21)-F(9992,10**30)>m
    assert F(1057,1024)*2**113*F(900,28*489**2)*m*m > F(143,100)
    r = k-2+r0
    assert F(3,2)*F(1168,1000)-F(7,4)==F(1,500) and r>=9
    assert F(7,4)*F(143,100)>F(5,2)
    assert 5*32768 < 2**18 and r<2**71
    return dict(width=width,k=k,Q=q,Q_floor=r0,R=r,
                selector_mass_units="273/100000",weight_window_factor="273/50000",
                seed_factor="7/4",annular_factor="143/100",count_factor="5/2")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
