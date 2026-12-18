#!/usr/bin/env python3
"""Exact relative overlap and independent arithmetic of the 201.1B census."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=617500000,155708135840
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert r>1 and l3>F(109861228,10**8)
    x=F(101,10000)*F(109861228,10**8)
    v=1/(1+x+x*x/2+x**3/6)/r
    A=F(2900**2*m,2**95)
    retained=1-v-A*(1+v*3**18)
    assert retained>F(13,10000000)
    v2=1/(1+x+x*x/2)/r
    assert 1-v2-A*(1+v2*3**18)<F(13,10000000)
    assert 2*m*(F(2900,2**47)-F(2,2**145))>F(6416,1000)
    assert F(99,5000*2**206)+F(7,2**145)<F(6,1000)
    mass=F(378552,10**17)
    assert F(378553,10**17)-F(4093,10**29)>mass
    assert (89*265000000000)**2<2**89
    ann=F(1057,1024)*2**89*F(900,28*489**2)*mass*mass
    assert ann>F(123,100)
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    assert Q==96149773724256864160
    assert floor(Q*lo)==floor(Q*hi)==152393785805771473727
    assert floor(k*lo)==floor(k*hi)==246791556363
    assert F(99,10000)<F(101,10101)
    assert 4*k+1<2**41 and 3**15601<2**24727
    assert 41+F(24727*L,15601)<2**30
    return dict(width=L,k=k,Q=Q,R=152393785961479609565,
                overlap_units="2900/2^47",retained_relative_lower="13/10000000",
                annulus_multiplier="123/100",denominator_log2_saving_in_M=">641/100")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
