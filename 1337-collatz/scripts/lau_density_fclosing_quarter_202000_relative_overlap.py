#!/usr/bin/env python3
"""Exact relative overlap and independent arithmetic of the 202B census."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=619350000,155621846029
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert r>1 and l3>F(109861228,10**8)
    x=F(19,1250)*F(109861228,10**8)
    v=1/(1+x+x*x/2)/r
    A=F(217**2*m,2**87)
    retained=1-v-A*(1+v*3**18)
    assert retained>F(1,7000)
    assert 2*m*(F(217,2**43)-F(2,2**145))>F(7678,1000)
    assert F(149,5000*2**206)+F(7,2**145)<F(8,1000)
    mass=F(1,3990000000)
    assert F(251153,10**15)-F(4068,10**29)>mass
    assert (89*3990000000)**2<2**77
    ann=F(1057,1024)*2**77*F(900,28*489**2)*mass*mass
    assert ann>F(131,100)
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    assert Q==96384390181200603971
    assert floor(Q*lo)==floor(Q*hi)==152765644092079361046
    assert floor(k*lo)==floor(k*hi)==246654790248
    assert F(149,10000)<F(19,1269)
    assert 4*k+1<2**41 and 3**15601<2**24727
    assert 41+F(24727*L,15601)<2**30
    return dict(width=L,k=k,Q=Q,R=152765644247701207073,
                overlap_units="217/2^43",retained_relative_lower="1/7000",
                annulus_multiplier="131/100",denominator_log2_saving_in_M=">767/100")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
