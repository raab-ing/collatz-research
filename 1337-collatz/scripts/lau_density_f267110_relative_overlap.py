#!/usr/bin/env python3
"""Exact reserve, relative overlap and weighted annuli on the 267110 ridge."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=1234400000,448997725357
    m=k-4
    reserve=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(109861228,700*10**8)
    u=1/(1+x+x*x/2+x**3/6)
    assert 1-u/reserve>F(319,100000)
    loss=F(9*m*(1+3**18),2**79)
    assert loss<F(259,100000)
    assert F(319-259,100000)==F(3,5000)
    assert 3*m>2**40 and (3*m-2**40)*2**100 > m*2**40

    l2,u2=log_interval(F(2))
    ln32,up32=log_interval(F(3,2))
    lo,hi=1+ln32/u2,1+up32/l2
    q=(k-2)*L-k
    f=floor(q*lo)
    assert f==floor(q*hi)==878454041185810395055
    assert q*lo-f>F(11,20) and 2**11*50**20>73**20
    r=k-2+f
    assert floor(k*lo)==floor(k*hi)==711644557599
    assert F(3,2)*F(73,50)-F(109,50)==F(1,100)
    mass=F(4492509,10**17)
    assert F(4492510,10**17)-F(1001,10**29)>mass
    interval=F(1057,1024)*2**82*F(900,28*489**2)*mass*mass
    assert interval>F(27,20)
    assert F(109,50)*F(27,20)>F(147,50)
    return dict(width=L,k=k,R=r,relative_pair_upper="259/100000",
                relative_selector_lower="319/100000",retained_selector_lower="3/5000",
                compression_per_spacing="floor(3M/2^39)-1",mass_lower=str(mass),
                count_factor="147/50")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
