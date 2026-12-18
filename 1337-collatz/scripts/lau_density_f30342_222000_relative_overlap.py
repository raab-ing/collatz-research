#!/usr/bin/env python3
"""Directed relaxed reserve, pair loss and census on §297's 660M profile."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=660000000,158995130157
    m=k-4
    r=F(3**67,4900000000*2**74)
    # Delta > -3/5000, so this rational strictly exceeds 3**(-Delta).
    assert 100066**5000 > 27*100000**5000
    v=F(100066,100000)/r
    assert 1-v>F(97,100000)
    assert F(9*m,2**79)*(1+3**18)< F(92,100000)
    assert F(97-92,100000)==F(1,20000)
    assert (30*m-8*2**39)*2**145>20*m*2**39
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    f=floor(Q*lo)
    assert f==floor(Q*hi)==166320870349348656469
    assert Q*lo-f>F(1,5) and 2*50**5>57**5
    assert floor(k*lo)==floor(k*hi)==252001319096
    R=k-2+f
    assert F(3,2)*F(57,50)-F(17,10)==F(1,100)
    assert R>7
    mass=F(7954989,10**16)
    assert F(7954990,10**16)-F(3581,10**29)>mass
    ann=F(1057,1024)*2**74*F(900,28*489**2)*mass*mass
    assert ann>F(33,20) and F(33,20)*F(17,10)>F(14,5)
    return dict(width=L,k=k,Q=Q,R=R,selector_relative_lower="97/100000",
                overlap_relative_upper="92/100000",retained_relative_lower="1/20000",
                overlap_units="3/2^39",height_gain_in_M=">4/5",count_multiplier="14/5")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
