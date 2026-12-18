#!/usr/bin/env python3
"""Replay the relative reserve, overlap debit and census multiplier of §286."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L, k = 711000000, 137300528948
    m = k - 4
    r = F(3**67, 4900000000 * 2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(1833, 10000) * F(109861228, 10**8)
    v = 1 / (1 + x + x*x/2 + x**3/6) / r
    assert 1-v > F(1836, 10000)
    loss = F(2500*m, 2**79) * (1 + F(8164, 10000)*3**18)
    assert loss < F(1797, 10000)
    assert F(1836, 10000) - F(1797, 10000) == F(39, 10000) > F(1, 300)
    # With M>2^145, the -1 after the floor costs less than 2m.
    assert (500*m - 124*2**39)*2**145 > 20*m*2**39

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*L-k
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 154725110665191051556
    assert Q*lo-f > F(23, 50) and 2**23*100**50 > 137**50
    R = k-2+f
    assert floor(k*lo) == floor(k*hi) == 217616189711
    assert F(3,2)*F(137,100) - F(41,20) == F(1,200)
    assert 200 < 2**8 and R > 8

    mass = F(4499659, 10**13)
    assert F(4499660, 10**13) - F(3133, 10**29) > mass
    ann = F(1057,1024)*2**56*F(900,28*489**2)*mass*mass
    assert ann > F(101,50) and F(101,50)*F(41,20) > F(41,10)
    return dict(width=L, k=k, Q=Q, R=R, selector_relative_lower="1836/10000",
                overlap_relative_upper="1797/10000", retained_relative_lower="39/10000",
                overlap_units="50/2^39", height_gain_in_M=">124/10",
                count_multiplier="41/10")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
