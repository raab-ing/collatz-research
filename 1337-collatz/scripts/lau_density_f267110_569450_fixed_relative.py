#!/usr/bin/env python3
"""Exact relative pair and terminal debit for the shorter 569.450B suffix."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    ell,k=1234249936,449734680871
    d=F(799443664156190040229,2**79)
    assert d>F(1,760)
    assert F(1759834790673219167370395,2**79)<3
    assert F(2392942905435414680938463524570125312,2**80)>36
    rho=F(3**67,4900000000*2**74)
    log3,_=log_interval(F(3),n=20)
    assert log3>F(109861228,10**8)
    x=F(109861228,760*10**8)
    v=1/(1+x+x*x/2+x**3/6)
    assert 1-v/rho>F(306,100000)
    assert F(81*730*(k-5),2**63)<F(289,100000)
    assert F(28,400000)==F(7,100000)
    assert F(306-289-7,100000)==F(1,10000)

    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    q=(k-2)*ell-k-206
    f=floor(q*lo)
    assert f==floor(q*hi)==879788910711026615990
    assert q*lo-f>F(39,50) and 2**39*100**50>171**50
    assert floor(k*lo)==floor(k*hi)==712812604454
    assert F(3,20000)*2**13*F(171,100)>F(2101,1000)
    assert 85*F(111,100)*F(21,10)>198
    return dict(ell=ell,k=k,Q=q,R=k-15+f,selector_relative_lower="306/100000",
                overlap_relative_upper="289/100000",terminal_relative_upper="7/100000",
                legal_relative_lower="1/10000",count_numerator=198)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
