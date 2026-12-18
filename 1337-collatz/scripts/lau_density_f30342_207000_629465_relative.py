#!/usr/bin/env python3
"""Directed overlap on the 629465000 centered-histogram witness."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=629465000,163447971619
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(11,10000)*F(109861228,10**8)
    v=1/(1+x+x*x/2+x**3/6)/r
    assert 1-v>F(2835,10**6)
    assert F(83**2*m,2**87)*(1+F(997165,10**6)*3**18)<F(2812,10**6)
    assert F(2835-2812,10**6)==F(23,10**6)>F(1,50000)
    assert (8300*m-154*2**43)*2**145>200*m*2**43
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    f=floor(Q*lo)
    assert f==floor(Q*hi)==163068513900405990769
    assert Q*lo-f>F(19,50) and 2**19*10**50>13**50
    assert floor(k*lo)==floor(k*hi)==259058905835
    R=k-2+f
    assert F(3,2)*F(13,10)-F(97,50)==F(1,100) and R>7

    mass=F(1725279,10**16)
    assert F(1725280,10**16)-F(3936,10**29)>mass
    ann=F(1057,1024)*2**78*F(900,28*489**2)*mass*mass
    assert ann>F(31,25) and F(31,25)*F(97,50)>F(12,5)
    assert F(1,500*3**206)+F(7,2**145)<F(2,25)
    return dict(width=L,k=k,Q=Q,R=R,selector_relative_lower="2835/1000000",
                overlap_relative_upper="2812/1000000",retained_relative_lower="23/1000000",
                overlap_units="83/2^43",height_gain_in_M=">154/100",count_multiplier="12/5")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
