#!/usr/bin/env python3
"""Check the larger overlap funded by the exact reserve and eight seed bits."""
from fractions import Fraction as F
import json

from lau_density_ridge569985_terminal_relative_1235019936 import certificate as prior


def certificate():
    a=prior()
    k,ell,R=a["k"],a["ell"],a["R"]
    m=k-5
    x=F(71,1000)*F(109861228,10**8)
    v=1/(1+x+x*x/2+x**3/6)
    reserve=F(3**67,4900000000*2**74)
    assert 1-v/reserve>F(76,1000)
    gap=758*2**61-10000*730*m*23**2
    assert gap==1936107329469315616>0
    assert F(76,1000)-F(758,10000)-F(28,250000)>F(1,12000)
    assert F(1,8000)*2**14*F(28,25)>F(204,100)
    assert 85*F(99,50)*F(203,100)>341
    edge=7*m-2947*2**30
    assert edge==416059469>0 and edge*2**145>m*2**30
    assert 341*32768<2**24
    return dict(ell=ell,k=k,old_R=R,new_R=R-8,overlap_units="23/2^30",
                terminal_units="1/250000",pair_gap=gap,height_gain_gap=edge,
                exponent_saving_in_M=">5893",count_numerator=341)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
