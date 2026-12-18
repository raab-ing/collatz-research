#!/usr/bin/env python3
"""Replay the relative reserve, overlap debit and census multiplier of §281."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L, k = 877000000, 235261082398
    m = k - 4
    r = F(3**67, 4900000000 * 2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(323, 10000) * F(109861228, 10**8)
    v = 1 / (1 + x + x*x/2 + x**3/6) / r
    assert 1-v > F(364, 10000)
    assert r*r*(1-v) > F(9,250)
    loss = F(225*m, 2**79) * (1 + F(9636, 10000)*3**18)
    assert loss < F(327, 10000)
    assert F(364, 10000) - F(327, 10000) == F(37, 10000) > F(1, 280)
    # With M>2^145, the -1 after the floor costs less than 2m.
    assert (150*m - 64*2**39)*2**145 > 20*m*2**39

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*L-k
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 327015753906212333884
    assert Q*lo-f > F(19, 20) and 2**19*100**20 > 193**20
    R = k-2+f
    assert floor(k*lo) == floor(k*hi) == 372879993479
    assert F(3,2)*F(193,100) - F(289,100) == F(1,200)
    assert 200 < 2**8 and R > 8

    mass = F(5529089, 10**14)
    assert F(5529090, 10**14) - F(2011, 10**29) > mass
    ann = F(1057,1024)*2**62*F(900,28*489**2)*mass*mass
    assert ann > F(39,20) and F(39,20)*F(289,100) > F(28,5)
    return dict(width=L, k=k, Q=Q, R=R, selector_relative_lower="364/10000",
                overlap_relative_upper="327/10000", retained_relative_lower="37/10000",
                overlap_units="15/2^39", height_gain_in_M=">64/10",
                count_multiplier="28/5")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
