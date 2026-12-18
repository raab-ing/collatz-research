#!/usr/bin/env python3
"""Exact joined pair and terminal debit for the 569.985B fixed suffix."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    ell, k = 1235019936, 452104744976
    delta = F(85962592408523120565409,2**80)
    assert delta > F(71,1000)
    assert F(1760937227822947527829571,2**79)<3
    assert F(2406596451211552601039127349172954457,2**80)>36
    lower_log, _ = log_interval(F(3),n=10)
    assert lower_log>F(109,100)
    x=F(71,1000)*F(109,100)
    assert x/(1+x)>F(7,100)
    overlap=F(730*(k-5),2**53)
    assert overlap<F(37,1000)
    assert F(28,2000)==F(14,1000)
    assert F(7,100)-F(37,1000)-F(14,1000)==F(19,1000)

    q=(k-2)*ell-k-206
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    f=floor(q*lo)
    assert f==floor(q*hi)==884977082773990404710
    assert q*lo-f>F(17,100) and 2**17*25**100>28**100
    assert floor(k*lo)==floor(k*hi)==716569067185
    r=k-8+f
    before=F(57,2000)*2**6*F(28,25)
    assert before-F(203,100)>F(1,100)
    assert 85*F(99,50)*F(203,100)>341
    return dict(ell=ell,k=k,Q=q,R=r,
                overlap_relative_upper="37/1000",terminal_relative_upper="14/1000",
                legal_relative_lower="19/1000",count_numerator=341)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
