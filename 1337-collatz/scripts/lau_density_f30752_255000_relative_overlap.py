#!/usr/bin/env python3
"""Replay the relative reserve, overlap debit and census multiplier of §285."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L, k = 728000000, 151530135624
    m = k - 4
    r = F(3**67, 4900000000 * 2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3 > F(109861228, 10**8)
    x = F(103, 1000) * F(109861228, 10**8)
    v = 1 / (1 + x + x*x/2 + x**3/6) / r
    assert 1-v > F(1084, 10000)
    loss = F(1225*m, 2**79) * (1 + F(8916, 10000)*3**18)
    assert loss < F(1061, 10000)
    assert F(1084, 10000) - F(1061, 10000) == F(23, 10000) > F(1, 440)
    # With M>2^145, the -1 after the floor costs less than 2m.
    assert (350*m - 96*2**39)*2**145 > 20*m*2**39

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*L-k
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 174843455958194875524
    assert Q*lo-f > F(4, 9) and 2**4*25**9 > 34**9
    R = k-2+f
    assert floor(k*lo) == floor(k*hi) == 240169582693
    assert F(3,2)*F(34,25) - F(203,100) == F(1,100)
    assert 200 < 2**8 and R > 8

    mass = F(8639909, 10**13)
    assert F(8639910, 10**13) - F(2968, 10**29) > mass
    ann = F(1057,1024)*2**54*F(900,28*489**2)*mass*mass
    assert ann > F(93,50) and F(93,50)*F(203,100) > F(15,4)
    return dict(width=L, k=k, Q=Q, R=R, selector_relative_lower="1084/10000",
                overlap_relative_upper="1061/10000", retained_relative_lower="23/10000",
                overlap_units="35/2^39", height_gain_in_M=">96/10",
                count_multiplier="15/4")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
