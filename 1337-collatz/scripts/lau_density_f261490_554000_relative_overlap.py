#!/usr/bin/env python3
"""Replay the relative reserve, overlap debit and census multiplier of §259."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L, k = 1212000000, 423160306160
    m = k - 4
    r = F(3**67, 4900000000 * 2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(27, 2500) * F(109861228, 10**8)
    v = 1 / (1 + x + x*x/2 + x**3/6) / r
    assert 1-v > F(134, 10000)
    loss = F(49*m, 2**79) * (1 + F(9866, 10000)*3**18)
    assert loss < F(1312, 100000)
    assert F(134, 10000) - F(1312, 100000) == F(7, 25000) > F(1, 4000)
    # With M>2^145, the -1 after the floor costs less than 2m.
    assert (70*m - 53*2**39)*2**145 > 20*m*2**39

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*L-k
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 812880178398892642527
    assert Q*lo-f > F(2, 15) and 2**2*200**15 > 219**15
    R = k-2+f
    assert floor(k*lo) == floor(k*hi) == 670693217057
    assert F(3,2)*F(219,200) - F(41,25) == F(1,400)
    assert 400 < 2**9 and R > 9

    mass = F(2904329, 10**15)
    assert F(2904330, 10**15) - F(1039, 10**29) > mass
    ann = F(1057,1024)*2**70*F(900,28*489**2)*mass*mass
    assert ann > F(69,50) and F(69,50)*F(41,25) > F(9,4)
    return dict(width=L, k=k, Q=Q, R=R, selector_relative_lower="134/10000",
                overlap_relative_upper="1312/100000", retained_relative_lower="7/25000",
                overlap_units="7/2^39", height_gain_in_M=">53/10",
                count_multiplier="9/4")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
