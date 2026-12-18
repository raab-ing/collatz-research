#!/usr/bin/env python3
"""Exact scalar bounds for the sharper weak-endpoint census at §344."""
from fractions import Fraction as F
from math import isqrt
import json


def certificate():
    j = 81
    n = 2**j
    # The ceiling correction plus 64(j+1) is <= sqrt(n(j+1)).
    assert 65**2 * (j+1) <= n
    assert 2*(j+1) >= j+2
    assert 2*5635**2 < 2**26
    # Initial clipped approximant: exact ceiling of sqrt(256 n (j+1)).
    U = isqrt(256*n*(j+1)-1)+1+64*(j+1)
    sup = (160*(j+1)+2)*(2*U+1)
    assert F(sup,2**63)**2 < F(93,125)**3
    # Preserve the larger decay exponent in the L1 clipping comparison.
    assert F(37,20) < F(18693,10000) < 2
    assert 44 < 2**109
    # F_j = 2^(137/3) (j+2)^(4/3) 2^(-17j/60).
    first, ratio = F(3,4000), F(6,7)
    assert F((j+2)**80,2**(2520-2740+17*j)) < first**60
    assert F(j+3,j+2)**80 / 2**17 < ratio**60
    assert F(93,125)+first/(1-ratio) < F(3,4)
    # Weak endpoint shell factor, before layer-cake and annular census.
    assert 127**3 > 4*80**3
    assert F(1,2**66)+F(3,4)*F(127,80) < F(1191,1000)
    mass = F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29) > mass
    h, factor = 82, F(203,200)
    ann = F(1057,1024)*2**h*F(9,28)*F(1000,1191)**2*mass**2
    assert ann > factor
    assert factor*2**(234-219) > F(123,100)*2**14
    return {
        "initial_clipping_depth_exponent": j,
        "initial_linf_upper": sup,
        "scaled_initial_l3_upper": "93/125",
        "scaled_first_difference_l3_upper": str(first),
        "adjacent_geometric_ratio_upper": str(ratio),
        "scaled_l3_total_upper": "3/4",
        "weak_endpoint_K_upper": "(1191/1000)*2^66",
        "terminal_mass_lower": str(mass),
        "old_annulus_multiplier": "123/100",
        "old_log2_addend": 234,
        "new_annulus_multiplier": str(factor),
        "new_log2_addend": 219,
        "count_coefficient_gain": ">2^14",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
