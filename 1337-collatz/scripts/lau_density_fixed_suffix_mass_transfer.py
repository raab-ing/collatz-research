#!/usr/bin/env python3
"""Exact arithmetic for the post-debit reserve and signed-tail census."""
from fractions import Fraction as F
from math import floor
import json


def log_interval(x, n=96):
    z = (x - 1)/(x + 1)
    lower = 2 * sum(z**(2*i+1)/(2*i+1) for i in range(n))
    return lower, lower + 2*z**(2*n+1)/((2*n+1)*(1-z*z))


def certificate():
    ell, k = 1235034936, 450073607137
    Q = (k-2)*ell-k-206
    a, b = log_interval(F(2))
    c, d = log_interval(F(3, 2))
    lo, hi = 1+c/b, 1+d/a
    qfloor = floor(Q*lo)
    assert qfloor == floor(Q*hi) == 881011911368411012457
    assert floor(k*lo) == floor(k*hi) == 713349789876
    assert Q*lo-qfloor > F(439, 1000)
    assert 2**439*200**1000 > 271**1000
    delta = F(2086101827610120548815, 604462909807314587353088)
    ell_lo, _ = log_interval(F(3), n=6)
    assert delta > F(69, 20000) and ell_lo > F(10985, 10000)
    x = F(69, 20000)*F(10985, 10000)
    rho = F(626,625)
    seed_factor = 128*F(271,200)*F(3,2)*rho*(rho-1/(1+x+x*x/2))
    assert seed_factor > F(701,500)
    R = k-9+qfloor
    # R >= 9 already implies 2^R / 500 > 1.
    assert R >= 9
    assert F(442158,10**20)-F(9992,10**30)>F(442150,10**20)
    annular_gap=145*442150**2-351*284137**2
    assert annular_gap == 9434258581 > 0
    assert 85*F(351,100)*F(7,5)>417
    assert 417*32768<2**24
    return dict(k=k,ell=ell,Q=Q,Q_floor=qfloor,R=R,k_floor=floor(k*lo),
                fractional_lower="439/1000",before_deletion_lower="701/500",
                after_deletion_lower="7/5",annular_comparison=annular_gap,
                count_numerator=417)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
