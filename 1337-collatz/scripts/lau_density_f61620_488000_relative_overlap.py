#!/usr/bin/env python3
"""Replay the relative reserve, overlap debit and census multiplier of §272."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L, k = 1125000000, 271794061542
    m = k - 4
    r = F(3**67, 4900000000 * 2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(681, 5000) * F(109861228, 10**8)
    v = 1 / (1 + x + x*x/2 + x**3/6) / r
    assert 1-v > F(14, 100)
    assert r*r*(1-v) > F(7,50)
    loss = F(900*m, 2**79) * (1 + F(86, 100)*3**18)
    assert loss < F(135, 1000)
    assert F(14, 100) - F(135, 1000) == F(1, 200)
    # With M>2^145, the -1 after the floor costs less than 2m.
    assert (300*m - 148*2**39)*2**145 > 20*m*2**39

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*L-k
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 484631319461264599294
    assert Q*lo-f > F(23, 50) and 2**23*100**50 > 137**50
    R = k-2+f
    assert floor(k*lo) == floor(k*hi) == 430783395462
    assert F(3,2)*F(137,100) - F(41,20) == F(1,200)
    assert 200 < 2**8 and R > 8

    mass = F(451938, 10**11)
    assert F(451939, 10**11) - F(1233, 10**29) > mass
    ann = F(1057,1024)*2**49*F(900,28*489**2)*mass*mass
    assert ann > F(159,100) and F(159,100)*F(41,20) > F(13,4)
    return dict(width=L, k=k, Q=Q, R=R, selector_relative_lower="14/100",
                overlap_relative_upper="135/1000", retained_relative_lower="1/200",
                overlap_units="30/2^39", height_gain_in_M=">148/10",
                count_multiplier="13/4")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
