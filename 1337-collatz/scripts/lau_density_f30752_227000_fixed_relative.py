#!/usr/bin/env python3
"""Directed reserve and conditional union charges for the 227B fixed suffix."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    ell, k = 676999936, 123382845122
    dlast = F(909006431524199172598375, 2**78)
    delta = F(267546633140843697774669, 2**80)
    surplus = F(486723676227133624209901629464030464, 2**80)
    assert dlast < F(301,100) and delta > F(11,50) and surplus > 36
    r = F(3**67, 4900000000*2**74)
    log3, _ = log_interval(F(3), n=20)
    assert log3 > F(109861228, 10**8)
    x = F(11,50)*F(109861228,10**8)
    v = 1/(1+x+x*x/2+x**3/6)/r
    assert 1-v > F(2158,10000) and 103**50 > 3*100**50
    assert 1 + v*729*F(103,100) < 590
    assert 1 + v*27*F(103,100) < 23
    assert F(81**2*590*(k-5),2**61) < F(2072,10000)
    assert F(2158-2072-23,10000) == F(63,10000) > F(3,500)

    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3,2))
    lo, hi = 1+l32/u2, 1+u32/l2
    Q = (k-2)*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 132392200008831347161
    assert Q*lo-f > F(3,50) and 2**3*25**50 > 26**50
    assert floor(k*lo) == floor(k*hi) == 195557182750
    assert F(3,2)*F(3,500)*2**8*F(26,25) > F(479,200)
    mass = F(2941789,10**15)
    assert F(2941790,10**15)-F(3474,10**29) > mass
    ann = F(1057,1024)*2**70*F(900,28*489**2)*mass*mass
    assert ann > F(141,100) and 85*F(141,100)*F(239,100) > 286
    assert 4*k+1 < 6*(122210871926-2)
    assert 400064 == 12*33338+8 and 3**12 > 2**19 and 3**8 > 2**12
    assert 19*33338+12-1 == 633433
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41*15601+24727*ell < 2**30*15601
    return dict(ell=ell,k=k,Q=Q,R=k-10+f,selector_relative_lower="2158/10000",
                overlap_relative_upper="2072/10000",terminal_relative_upper="23/10000",
                legal_relative_lower="3/500",count_numerator=286,
                exponent_ratio_upper="2^-633433",tower_ceiling=30)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
