#!/usr/bin/env python3
"""Replay the relative reserve, overlap debit and census multiplier of §268."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L, k = 1202050000, 406806931124
    m = k - 4
    r = F(3**67, 4900000000 * 2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(81, 2000) * F(109861228, 10**8)
    v = 1 / (1 + x + x*x/2 + x**3/6) / r
    assert 1-v > F(45, 1000)
    loss = F(169*m, 2**79) * (1 + F(955, 1000)*3**18)
    assert loss < F(421, 10000)
    assert F(45, 1000) - F(421, 10000) == F(29, 10000) > F(1, 360)
    # With M>2^145, the -1 after the floor costs less than 2m.
    assert (130*m - 96*2**39)*2**145 > 20*m*2**39

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*L-k
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 775050262537682118508
    assert Q*lo-f > F(1, 5) and 2*50**5 > 57**5
    R = k-2+f
    assert floor(k*lo) == floor(k*hi) == 644773730864
    assert F(3,2)*F(57,50) - F(17,10) == F(1,100)
    assert 100 < 2**7 and R > 7

    mass = F(4605669, 10**16)
    assert F(4605670, 10**16) - F(1057, 10**29) > mass
    ann = F(1057,1024)*2**75*F(900,28*489**2)*mass*mass
    assert ann > F(111,100) and F(111,100)*F(17,10) > F(47,25)
    return dict(width=L, k=k, Q=Q, R=R, selector_relative_lower="45/1000",
                overlap_relative_upper="421/10000", retained_relative_lower="29/10000",
                overlap_units="13/2^39", height_gain_in_M=">96/10",
                count_multiplier="47/25")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
