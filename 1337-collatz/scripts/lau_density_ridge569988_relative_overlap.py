#!/usr/bin/env python3
"""Exact arithmetic for interior overlap charged relative to selector mass."""
from fractions import Fraction as F
import json

from lau_density_ridge569988_weight_transfer import certificate as ridge


def certificate():
    base = ridge()
    L, k = base["width"], base["k"]
    m = k-4
    rho = F(3**67, 4900000000*2**74)
    x = F(109861228, 10**11)
    upper = 1/(1+x+x*x/2+x**3/6)
    assert 1-upper/rho > F(27,10000)

    # Put U=floor(3M/2**39)-1. Then U(U+1)/M**2 < 9/2**78.
    # The extra factor 1/2 counts the triangular bad pairs.
    union = F(9*m*(1+3**18), 2**79)
    assert union < F(26,10000)
    assert F(27,10000)-F(26,10000)==F(1,10000)
    # Check mU > 2M without materializing M=2*3**L.
    assert 3*m>2**40
    assert (3*m-2**40)*2**100 > 2*m*2**39
    assert F(3,2**39)<F(1,4) and L>100
    return dict(width=L,k=k,compressed_spacings=m,
                selector_relative_lower="27/10000",
                bad_pairs_relative_upper="26/10000",
                bad_pairs_bound_numerator=9*m*(1+3**18),
                bad_pairs_bound_denominator=2**79,
                remaining_selector_lower="1/10000",
                new_weight_window_factor="1/5000",
                R=base["R"],count_factor=base["count_factor"])


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
