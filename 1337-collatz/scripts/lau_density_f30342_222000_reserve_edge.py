#!/usr/bin/env python3
"""Directed reserve edge and a finer dyadic overlap on the 660M witness."""
from fractions import Fraction as F
from math import factorial
import json


def certificate():
    r=F(3**67,4900000000*2**74)
    # exp(1099/1000)>3, then use j!>=2 for each j>=2.
    assert sum(F(1099,1000)**j/factorial(j) for j in range(7))>3
    x=F(1483,10**6)*F(1099,1000)
    V=1+x+x*x/(2*(1-x))
    assert 1-V/r>F(1,10**6)
    extra=F(1483,10**6)-F(1,1024)
    # These are the two exact relaxed-grid face excesses in §297.
    faces=[-F(744025386307668219972218679291343,2**80),
           -F(372118831688954075681289111749589,2**79)]
    assert 0<extra<F(1,1000) and max(faces)+extra<0
    assert 100066**5000>27*100000**5000
    assert 1-F(100066,100000)/r>F(970,10**6)
    m=158995130153
    loss=lambda z:F(z*z*m*(1+3**18),2**91)
    assert loss(197)<F(966,10**6)
    assert loss(198)>F(975,10**6)
    assert F(970-966,10**6)==F(1,250000)
    # The floor difference loses at most 1, and the old H obeys 2H<=Y/5000.
    assert F(10*m,2**45)>F(9,200)
    assert F(2*m+7,2**145)+F(1,10000*3**206)<F(1,200)

    return dict(compatible_delta_cutoff="-1483/1000000",
                selector_floor_at_cutoff="1/1000000",face_slack_stays_negative=True,
                overlap_units="197/2^45",pair_budget="966/1000000",
                retained_budget="4/1000000",exponent_gain_in_M=">1/25")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
