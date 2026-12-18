#!/usr/bin/env python3
"""Exact overlap reserve and denominator comparison for the section 322 witness."""
from fractions import Fraction as F
import json
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=624400000,160870713906
    m=k-4
    r=F(3**67,4900000000*2**74)
    l3,_=log_interval(F(3),n=20)
    assert l3>F(109861228,10**8)
    x=F(109861228,10**12)
    v=1/(1+x+x*x/2)/r
    A=F(65**2*m,2**87)
    retained=1-v-A*(1+v*3**18)
    assert retained>F(1,25000)
    # U=floor(65M/2^43)-1 exceeds 65M/2^43-2.
    # The bounds below use M>2^140 and 3^206>2^206.
    assert 2*m*(F(65,2**43)-F(2,2**140))>F(2377,1000)
    assert F(1,1000*2**206)+F(7,2**140)<F(7,1000)
    assert F(257437,10**14)-F(4001,10**29)>F(1,389000000)
    assert (89*389000000)**2<2**71
    return dict(width=L,k=k,overlap_units="65/2^43",
                retained_relative_lower="1/25000",terminal_length_lower="floor(Y/12500)",
                denominator_log2_saving_in_M=">237/100")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
