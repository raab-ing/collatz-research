#!/usr/bin/env python3
"""Retain the directed selector margin in the fixed-pair rejection bound."""
from fractions import Fraction as F
import json

from lau_density_f267110_569450_relative_overlap import certificate as prior


def certificate():
    a=prior()
    m=a["k"]-4
    assert 3**87*7**100 > 18**100
    cap=1+F(7,18)*3**18
    loss=F(37**2*m,2**77)*cap
    assert loss<F(604,1000)
    assert F(11,18)-F(604,1000)>F(7,1000)
    height_gap=15*m-24*2**38
    assert height_gap==30640785639>0 and height_gap*2**100>m*2**38
    return dict(width=a["width"],R=a["R"],selector_relative_lower="11/18",
                overlap_loss_upper="604/1000",retained_relative_lower="7/1000",
                overlap_fraction="37/2^38",terminal_factor="7/500",
                extra_exponent_gain_in_M=">47",count_factor=a["count_factor"])


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
