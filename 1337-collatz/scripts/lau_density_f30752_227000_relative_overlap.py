#!/usr/bin/env python3
"""Replay the relative reserve, overlap debit and census multiplier of §293."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L, k = 670500000, 154998813884
    m = k - 4
    r = F(3**67, 4900000000 * 2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(293, 10000) * F(109861228, 10**8)
    v = 1 / (1 + x + x*x/2 + x**3/6) / r
    assert 1-v > F(3325, 100000)
    loss = F(324*m, 2**79) * (1 + F(96675, 100000)*3**18)
    assert loss < F(3112, 100000)
    assert F(3325, 100000) - F(3112, 100000) == F(213, 100000) > F(1, 500)
    # With M>2^145, the -1 after the floor costs less than 2m.
    assert (1800*m - 507*2**39)*2**145 > 200*m*2**39

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*L-k
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 164719929539844917318
    assert Q*lo-f > F(4, 13) and 2**4*200**13 > 247**13
    R = k-2+f
    assert floor(k*lo) == floor(k*hi) == 245667307662
    assert F(3,2)*F(247,200) - F(37,20) == F(1,400)
    assert 400 < 2**9 and R > 9

    mass = F(2941789, 10**15)
    assert F(2941790, 10**15) - F(3474, 10**29) > mass
    ann = F(1057,1024)*2**70*F(900,28*489**2)*mass*mass
    assert ann > F(141,100) and F(141,100)*F(37,20) > F(13,5)
    return dict(width=L, k=k, Q=Q, R=R, selector_relative_lower="3325/100000",
                overlap_relative_upper="3112/100000", retained_relative_lower="213/100000",
                overlap_units="18/2^39", height_gain_in_M=">507/100",
                count_multiplier="13/5")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
