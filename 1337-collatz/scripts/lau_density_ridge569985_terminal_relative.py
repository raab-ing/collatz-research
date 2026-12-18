#!/usr/bin/env python3
"""Exact joined pair and terminal debit for the 569.985B fixed suffix."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    ell, k = 1235020936, 450694678024
    delta = F(297481297592214252751,2**80)
    assert delta > F(1,4100)
    assert F(1760938656428967871286761,2**79)<3
    assert F(2398349635954577416487669708723938128,2**80)>36
    lower_log, _ = log_interval(F(3),n=20)
    assert lower_log>F(109861228,10**8)
    x=F(109861228,4100*10**8)
    v=1/(1+x+x*x/2+x**3/6)
    rho=F(3**67,4900000000*2**74)
    assert 1-v/rho>F(18,10000)
    overlap=F(36*730*(k-5),2**63)
    assert overlap<F(13,10000)
    assert F(28,112000)==F(1,4000)
    assert F(18,10000)-F(13,10000)-F(1,4000)==F(1,4000)

    q=(k-2)*ell-k-206
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    f=floor(q*lo)
    assert f==floor(q*hi)==882217647050961875963
    assert q*lo-f>F(83,100) and 2**83*100**100>177**100
    assert floor(k*lo)==floor(k*hi)==714334163942
    r=k-14+f
    before=F(3,8000)*2**12*F(177,100)
    assert before==F(16992,6250) and before-F(27,10)>F(1,100)
    assert 85*F(99,50)*F(27,10)>454
    return dict(ell=ell,k=k,Q=q,R=r,
                overlap_relative_upper="13/10000",terminal_relative_upper="1/4000",
                legal_relative_lower="1/4000",count_numerator=454)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
