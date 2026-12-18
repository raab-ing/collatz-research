#!/usr/bin/env python3
"""Exact relative overlap and independent arithmetic of the 200.95B census."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=617190000,155834557692
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert r>1 and l3>F(109861228,10**8)
    x=F(151,10000)*F(109861228,10**8)
    v=1/(1+x+x*x/2+x**3/6)/r
    A=F(3473**2*m,2**95)
    retained=1-v-A*(1+v*3**18)
    assert retained>F(1,250000)
    assert 1-v-F(3474**2*m,2**95)*(1+v*3**18)<0
    assert 2*m*(F(3473,2**47)-F(2,2**145))>F(7691,1000)
    assert F(37,1250*2**206)+F(7,2**145)<F(1,1000)
    mass=F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29)>mass
    assert (89*1060000000000)**2<2**93
    ann=F(1057,1024)*2**93*F(900,28*489**2)*mass*mass
    assert ann>F(123,100)
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    assert Q==96179530504856542308
    assert floor(Q*lo)==floor(Q*hi)==152440949187164150390
    assert floor(k*lo)==floor(k*hi)==246991930258
    assert F(37,2500)<F(151,10151)
    assert 4*k+1<2**41 and 3**15601<2**24727
    assert 41+F(24727*L,15601)<2**30
    return dict(width=L,k=k,Q=Q,R=152440949342998708080,
                overlap_units="3473/2^47",retained_relative_lower="1/250000",
                annulus_multiplier="123/100",denominator_log2_saving_in_M=">769/100")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
