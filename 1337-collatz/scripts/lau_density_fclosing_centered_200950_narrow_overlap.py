#!/usr/bin/env python3
"""Exact relative overlap and independent arithmetic of the 200.95B census."""
from fractions import Fraction as F
from math import floor, factorial
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=617165900,159155332506
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert r>1 and l3>F(109861228,10**8)
    x=F(3463,5000)*F(109861228,10**8)
    v=1/(sum(x**j/factorial(j) for j in range(9)))/r
    A=F(27106**2*m,2**95)
    retained=1-v-A*(1+v*3**18)
    assert retained>F(1,40000)
    assert 1-v-F(27107**2*m,2**95)*(1+v*3**18)<0
    assert 2*m*(F(27106,2**47)-F(2,2**145))>F(61306,1000)
    assert F(4091,5000*2**206)+F(7,2**145)<F(6,1000)
    mass=F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29)>mass
    assert (89*1060000000000)**2<2**93
    ann=F(1057,1024)*2**93*F(900,28*489**2)*mass*mass
    assert ann>F(123,100)
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    assert Q==98225243865475081094
    assert floor(Q*lo)==floor(Q*hi)==155683328150968790006
    assert floor(k*lo)==floor(k*hi)==252255233811
    assert F(4091,10000)<F(3463,8463)
    assert 4*k+1<2**41 and 3**15601<2**24727
    assert 41+F(24727*L,15601)<2**30
    return dict(width=L,k=k,Q=Q,R=155683328310124122510,
                overlap_units="27106/2^47",retained_relative_lower="1/40000",
                annulus_multiplier="123/100",denominator_log2_saving_in_M=">613/10")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
