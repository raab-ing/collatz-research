#!/usr/bin/env python3
"""Exact relative overlap and independent arithmetic of the 201B census."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=617280000,156896295252
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert r>1 and l3>F(109861228,10**8)
    x=F(1,500)*F(109861228,10**8)
    v=1/(1+x+x*x/2+x**3/6)/r
    A=F(1581**2*m,2**95)
    retained=1-v-A*(1+v*3**18)
    assert retained>F(1,10000000)
    assert 1-v-F(1582**2*m,2**95)*(1+v*3**18)<0
    assert 2*m*(F(1581,2**47)-F(2,2**145))>F(3525,1000)
    assert F(19,5000*2**206)+F(7,2**145)<F(5,1000)
    mass=F(326795,10**17)
    assert F(326796,10**17)-F(4096,10**29)>mass
    assert (89*307000000000)**2<2**90
    ann=F(1057,1024)*2**90*F(900,28*489**2)*mass*mass
    assert ann>F(183,100)
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    assert Q==96848944975023704748
    assert floor(Q*lo)==floor(Q*hi)==153501946019819223972
    assert floor(k*lo)==floor(k*hi)==248674744476
    assert F(19,10000)<F(1,501)
    assert 4*k+1<2**41 and 3**15601<2**24727
    assert 41+F(24727*L,15601)<2**30
    return dict(width=L,k=k,Q=Q,R=153501946176715519222,
                overlap_units="1581/2^47",retained_relative_lower="1/10000000",
                annulus_multiplier="183/100",denominator_log2_saving_in_M=">88/25")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
