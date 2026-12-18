#!/usr/bin/env python3
"""Verify the 629.5M floor, compatibility and relative overlap arithmetic."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    D0,d,L,k,J,G=207000000000,232527240000,629500000,159804191147,503599953,420305027
    m=k-4
    assert d==D0+D0*12332//100000
    assert 1<=J<=L+1 and 0<G<J
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(83,10000)*F(109861228,10**8)
    v=1/(1+x+x*x/2+x**3/6)/r
    assert 1-v>F(1069,100000)
    assert F(100*m,2**79)*(1+F(98931,100000)*3**18)<F(1014,100000)
    assert F(1069-1014,100000)==F(11,20000)>F(1,2000)
    assert (1000*m-290*2**39)*2**145>200*m*2**39
    lo2,hi2=log_interval(F(2))
    lo32,hi32=log_interval(F(3,2))
    lo,hi=1+lo32/hi2,1+hi32/lo2
    Q=(k-2)*L-k
    f=floor(Q*lo)
    assert f==floor(Q*hi)==159442057687932430095
    assert Q*lo-f>F(39,100) and 2**39*100**100>131**100
    assert floor(k*lo)==floor(k*hi)==253283650426
    R=k-2+f
    assert F(3,2)*F(131,100)-F(49,25)==F(1,200) and R>8
    mass=F(1725279,10**16)
    assert F(1725280,10**16)-F(3936,10**29)>mass>F(1,5800000000)
    assert (89*5800000000)**2<2**78 and F(41,5000)<F(83,10083)
    ann=F(1057,1024)*2**78*F(900,28*489**2)*mass*mass
    assert ann>F(31,25) and F(31,25)*F(49,25)>F(243,100)
    assert 4*k+1<2**41 and 3**15601<2**24727
    assert 41*15601+24727*L<2**30*15601
    return dict(width=L,k=k,Q=Q,R=R,selector_relative_lower="1069/100000",
                overlap_relative_upper="1014/100000",retained_relative_lower="11/20000",
                overlap_units="10/2^39",height_gain_in_M=">29/10",count_multiplier="243/100",
                tower_ceiling=30)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
