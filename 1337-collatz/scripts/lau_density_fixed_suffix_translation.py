#!/usr/bin/env python3
"""Exact arithmetic for translating the fixed suffix after gap rejection."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    ell, k = 1235034936, 450073607137
    a = k - 2
    q = (a - 1)*ell - k
    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1 + l32/u2, 1 + u32/l2
    qfloor = floor(q*lo)
    assert qfloor == floor(q*hi) == 881011911366453528723
    assert q*lo - qfloor > F(3, 10)
    assert 8*100**10 > 123**10
    r = a - 1 + qfloor
    old_r = 881011911818484619585
    assert old_r - r == 1957483728 < 2**40
    assert floor(k*lo) == floor(k*hi) == 713349789876
    assert 2**8 > 200 and r >= 8

    delta = F(2086101827610120548815, 604462909807314587353088)
    l3, _ = log_interval(F(3), n=6)
    assert delta > F(69, 20000) and l3 > F(10985, 10000)
    x = F(69, 20000)*F(10985, 10000)
    u = 1/(1+x+x*x/2)
    rho = F(626, 625)
    reserve = rho*(rho-u)
    assert reserve > F(539, 100000)
    # H = floor((539/50000)*3**(ell-206))-1; never materialize its power.
    assert ell - 206 >= 100 and 539*3**100 > 50000*(2**40+2)
    assert F(539, 50000) < F(1, 2)

    m = F(442150, 10**20)
    assert F(442158,10**20)-F(9992,10**30)>m
    annular = F(1057, 1024)*2**110*F(900, 28*489**2)*m*m
    assert annular > F(88, 25)
    assert F(3, 2)*F(123, 100)-F(46, 25) == F(1, 200)
    assert 85*F(88, 25)*F(46, 25) > 550
    assert 550*32768 < 2**25

    return dict(k=k, ell=ell, Q=q, Q_floor=qfloor, R=r, old_R_minus_R=old_r-r,
                selector_mass_units="539/100000",
                shifted_suffix_width_factor="539/50000",
                after_deletion_factor="46/25",
                annular_factor="88/25", count_numerator=550)


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
