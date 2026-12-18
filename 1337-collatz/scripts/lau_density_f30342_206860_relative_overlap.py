#!/usr/bin/env python3
"""Exact joint reserve and census on §318's 629190000 witness."""
from fractions import Fraction as F
from math import floor
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=629190000,161847493884
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(39,10000)*F(109861228,10**8)
    v=1/(1+x+x*x/2)/r
    A=F(121**2*m,2**87)
    # Use exactly the same upper v in the margin and the pair cap.
    retained=1-v-A*(1+v*3**18)
    assert retained>F(3,10**7)>F(1,4000000)
    assert (12100*m-222*2**43)*2**145>200*m*2**43
    assert F(1,2500*3**206)+F(7,2**145)<F(1,25)

    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=(k-2)*L-k
    f=floor(Q*lo)
    assert f==floor(Q*hi)==161401208196840521063
    assert Q*lo-f>F(5,8) and 2**5*50**8>77**8
    assert floor(k*lo)==floor(k*hi)==256522208641
    R=k-2+f
    assert F(3,2)*F(77,50)-F(23,10)==F(1,100) and R>7
    mass=F(2788429,10**19)
    assert F(2788430,10**19)-F(3940,10**29)>mass
    ann=F(1057,1024)*2**97*F(900,28*489**2)*mass*mass
    assert ann>F(1709,1000) and F(1709,1000)*F(23,10)>F(393,100)
    return dict(width=L,k=k,Q=Q,R=R,retained_relative_lower="3/10000000",
                overlap_units="121/2^43",height_gain_in_M=">222/100",
                count_multiplier="393/100")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
