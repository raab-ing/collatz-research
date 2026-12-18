#!/usr/bin/env python3
"""Exact overlap and terminal debit at the midpoint fixed-suffix witness."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    ell, k = 1235024436, 451591659778
    delta = F(1033628790884818390301377, 2**80)
    assert delta > F(17,20) and 3**17*2**20 > 5**20
    assert F(3521887334914685059881751,2**80) < 3
    assert F(2403601243295391023786811933485220956,2**80)>36
    overlap = F(730*(k-5),2**49)
    assert overlap < F(59,100)
    terminal = F(28,5600)
    assert F(3,5)-F(59,100)-terminal==F(1,200)
    q = (k-2)*ell-k-206
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    qfloor=floor(q*lo)
    assert qfloor==floor(q*hi)==883975959777588726141
    assert q*lo-qfloor>F(1,4) and 2*16**4>19**4
    assert floor(k*lo)==floor(k*hi)==715755846386
    assert F(3,400)*256*F(19,16)==F(57,25)
    assert F(57,25)-F(227,100)==F(1,100)
    assert 85*F(143,100)*F(227,100)>275
    return dict(ell=ell,k=k,Q=q,R=k-10+qfloor,
                overlap_relative_upper="59/100",terminal_relative_upper=str(terminal),
                legal_relative_lower="1/200",count_numerator=275)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
