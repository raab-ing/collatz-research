#!/usr/bin/env python3
"""Exact relative overlap and independent arithmetic of the 201.5B census."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=618320000,155818466373
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert r>1 and l3>F(109861228,10**8)
    x=F(7,1000)*F(109861228,10**8)
    v=1/(1+x+x*x/2)/r
    A=F(154**2*m,2**87)
    retained=1-v-A*(1+v*3**18)
    assert retained>F(1,9000)
    assert 2*m*(F(154,2**43)-F(2,2**145))>F(5456,1000)
    assert F(69,5000*2**206)+F(7,2**145)<F(6,1000)
    mass=F(871188,10**15)
    assert F(871189,10**15)-F(4082,10**29)>mass
    assert (89*1150000000)**2<2**74
    ann=F(1057,1024)*2**74*F(900,28*489**2)*mass*mass
    assert ann>F(198,100)
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    assert Q==96345673970698253627
    assert floor(Q*lo)==floor(Q*hi)==152704280350263109154
    assert floor(k*lo)==floor(k*hi)==246966426121
    assert F(69,10000)<F(7,1007)
    assert 4*k+1<2**41 and 3**15601<2**24727
    assert 41+F(24727*L,15601)<2**30
    return dict(width=L,k=k,Q=Q,R=152704280506081575525,
                overlap_units="154/2^43",retained_relative_lower="1/9000",
                annulus_multiplier="198/100",denominator_log2_saving_in_M=">109/20")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
