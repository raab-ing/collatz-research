#!/usr/bin/env python3
"""Directed overlap and census for the 632M centered-histogram witness."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=632000000,138370563586
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(363,2500)*F(109861228,10**8)
    v=1/(1+x+x*x/2+x**3/6)/r
    assert 1-v>F(1488,10000)
    assert F(44**2*m,2**79)*(1+F(8512,10000)*3**18)< F(1462,10000)
    assert F(1488-1462,10000)==F(13,5000)>F(1,400)
    assert (4400*m-1107*2**39)*2**145>200*m*2**39

    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    f=floor(Q*lo)
    assert f==floor(Q*hi)==138605281414760634260
    assert Q*lo-f>F(3,4) and 2**3*25**4>42**4
    assert floor(k*lo)==floor(k*hi)==219312154487
    R=k-2+f
    assert F(3,2)*F(42,25)-F(251,100)==F(1,100) and R>7
    mass=F(2059049,10**15)
    assert F(2059050,10**15)-F(3923,10**29)>mass
    ann=F(1057,1024)*2**71*F(900,28*489**2)*mass*mass
    assert ann>F(69,50) and F(69,50)*F(251,100)>F(69,20)
    return dict(width=L,k=k,Q=Q,R=R,selector_relative_lower="1488/10000",
                overlap_relative_upper="1462/10000",retained_relative_lower="13/5000",
                overlap_units="44/2^39",height_gain_in_M=">1107/100",
                count_multiplier="69/20")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
