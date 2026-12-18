#!/usr/bin/env python3
"""Directed arithmetic for the thin initial clipping in the terminal census."""
from fractions import Fraction as F
from math import isqrt
import json


def certificate():
    j=81
    n=2**j
    # Chernoff parameter (4/5)*sqrt((j+1)/n) is <=1/32.
    assert 16384*(j+1) <= 25*n
    assert 2*(j+1) >= j+2
    assert F(18,25) < F(3*20,80)
    assert F(36,35)*F(7,10)==F(18,25)
    assert F(19,20)<1 and n>80*j
    # 2 ceil((9/5)sqrt(n(j+1)))+1 <= 4 sqrt(n(j+1)).
    assert n*(j+1) > F(15,2)**2
    assert 2*84**2 < 128**2
    U=isqrt((81*n*(j+1)-1)//25)+1
    assert 25*(U-1)**2 < 81*n*(j+1) <= 25*U**2
    sup=(20*(j+1)+2)*(2*U+1)
    assert F(sup,2**57)**2 < F(7,10)**3
    # Mixing component F_j=2^(125/3)(j+2)^(4/3)2^(-17j/60).
    assert F((j+2)**80,2**(28*60-125*20+17*j)) < 1
    assert F(j+3,j+2)**80 / 2**17 < F(6,7)**60
    assert 7*2**28 < 2**31
    # The two clipping tails are summed separately from the mixing term.
    assert 2**7*(211**2+211) < 2**23
    norm=F(7,10)+F(1,128)+F(1,32768)
    assert 127**3 > 4*80**3
    assert F(1,2**62)+norm*F(127,80) < F(9,8)
    mass=F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29)>mass
    assert F(1057,1024)*2**82*F(9,28)*F(8,9)**2*mass**2>F(113,100)
    assert F(113,100)*2**8>F(203,200)*2**8
    return dict(initial_clipping_exponent=j,degree_window_U=U,
                initial_linf_upper=sup,initial_scaled_l3_upper="7/10",
                mixing_sum_l3_upper="2^31",clipping_sum_l3_upper="2^23",
                total_scaled_l3_upper=str(norm),weak_endpoint_K_upper="(9/8)*2^62",
                annulus_multiplier="113/100",log2_addend=211,
                count_coefficient_gain_vs_previous=">2^8")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
