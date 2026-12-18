#!/usr/bin/env python3
"""Directed 629215000 projected overlap and weighted census."""
import json
from fractions import Fraction as F
from math import floor
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=629215000,162633773188
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(41,10000)*F(109861228,10**8)
    v=1/(1+x+x*x/2)/r
    assert v<F(993884,10**6)
    assert F(122**2*m,2**87)*(1+F(993884,10**6)*3**18)<F(6024,10**6)
    assert F(6116-6024,10**6)==F(92,10**6)>F(1,11000)
    assert F(244*m,2**43)>F(451,100)
    assert F(2*m+7,2**145)+F(1,125*3**206)<F(1,100)

    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    f=floor(Q*lo)
    assert f==floor(Q*hi)==162191763589106769026
    assert Q*lo-f>F(81,100) and 2**81*4**100>7**100
    assert floor(k*lo)==floor(k*hi)==257768431853
    R=k-2+f
    assert F(3,2)*F(7,4)-F(131,50)==F(1,200) and R>8
    mass=F(573059,10**17)
    assert F(573060,10**17)-F(3939,10**29)>mass
    ann=F(1057,1024)*2**88*F(900,28*489**2)*mass*mass
    assert ann>F(141,100) and F(141,100)*F(131,50)>F(369,100)
    return dict(width=L,k=k,Q=Q,R=R,selector_relative_lower="6116/1000000",
                overlap_relative_upper="6024/1000000",retained_relative_lower="92/1000000",
                overlap_units="122/2^43",exponent_gain_in_M=">9/2",
                count_multiplier="369/100")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
