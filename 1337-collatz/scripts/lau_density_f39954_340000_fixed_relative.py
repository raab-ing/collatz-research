#!/usr/bin/env python3
"""Directed pair and terminal debits on the 340B four-envelope suffix."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    ell, k = 876999936, 235211986008
    dlast = F(3535325102138153927023847, 2**80)
    delta = F(30803529570037974695631, 2**80)
    surplus = F(1200391553485051537887927106124161437, 2**80)
    assert dlast < 3 and delta > F(1,40) and surplus > 36
    rho = F(3**67, 4900000000*2**74)
    log3, _ = log_interval(F(3), n=20)
    assert log3 > F(109861228, 10**8)
    x = F(109861228, 40*10**8)
    v = 1/(1+x+x*x/2+x**3/6)
    assert 1-v/rho > F(2867,100000)
    assert F(361*730*(k-5), 2**61) < F(2690,100000)
    assert F(2867-2690-28,100000) > F(7,5000)

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3,2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 326947485470139711875
    assert Q*lo-f > F(49,100) and 2**49*5**100 > 7**100
    assert floor(k*lo) == floor(k*hi) == 372802177542
    assert F(3,2)*F(7,5000)*2**10*F(7,5) > F(301,100)
    mass = F(5529089,10**14)
    assert F(5529090,10**14)-F(2011,10**29) > mass
    ann = F(1057,1024)*2**62*F(900,28*489**2)*mass*mass
    assert ann > F(39,20) and 85*F(39,20)*3 > 497
    assert 4*k+1 < 6*(235261082398-2) and 3**64 > 2**101
    return dict(ell=ell,k=k,Q=Q,R=k-12+f,selector_relative_lower="2867/100000",
                overlap_relative_upper="2690/100000",terminal_relative_upper="28/100000",
                legal_relative_lower="7/5000",count_numerator=497,
                exponent_ratio_upper="2^-100")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
