#!/usr/bin/env python3
"""Directed reserve and relative overlap on the 555B Fourier-261490 ridge."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=1214000000,404932468647
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(43,1000)*F(109861228,10**8)
    u=1/(1+x+x*x/2+x**3/6)
    assert 1-u/r>F(47,1000)
    loss=F(169*m,2**79)*(1+F(953,1000)*3**18)
    assert loss<F(42,1000) and F(47-42,1000)==F(1,200)
    assert 13*m-9*2**39==316319767367
    assert (13*m-9*2**39)*2**100>2*m*2**39

    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    q=(k-2)*L-k
    f=floor(q*lo)
    assert f==floor(q*hi)==779148572004096445386
    assert q*lo-f>F(17,50) and 2**17*50**50>63**50
    assert floor(k*lo)==floor(k*hi)==641802778129
    assert F(3,2)*F(63,50)-F(47,25)==F(1,100)
    mass=F(6575889,10**15)
    assert F(6575890,10**15)-F(1036,10**29)>mass
    ann=F(1057,1024)*2**68*F(900,28*489**2)*mass*mass
    assert ann>F(177,100) and F(177,100)*F(47,25)>F(33,10)
    return dict(width=L,k=k,R=k-2+f,selector_relative_lower="47/1000",
                overlap_relative_upper="42/1000",retained_relative_lower="1/200",
                overlap_units="13/2^39",height_gain_in_M=">9",count_factor="33/10")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
