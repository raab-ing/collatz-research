#!/usr/bin/env python3
"""Exact retained-prefix mass and initial packing checks for the shifted H24 window."""
import json
from fractions import Fraction as F
from math import isqrt

import lau_density_window_ind as window


def ceil_tail_width(n):
    # z = 513/256; upward integer ceiling of z + sqrt(z*z + 4*n*z).
    a,b = 513,256
    v = a*a + 4*n*a*b
    x = (a+isqrt(v)+b-1)//b
    if (x*b-a)**2 < v:
        x += 1
    assert x*b>a and ((x-1)*b-a)**2 < v <= (x*b-a)**2
    return x


def certificate():
    window.X_LO, window.X_HI = F(23911,32768),F(23915,32768)
    q = window.Q
    assert q == 13 and window.Y_STAR == 481580
    w = window.X_HI-window.X_LO
    assert w == F(1,8192)
    words = window.window_words()
    max_deviation = max(abs(sum(p)-2*q) for p,_,_ in words)
    mass = sum((weight for _,_,weight in words),F(0))
    assert max_deviation == 23 and mass < F(3,4)
    D0, D, delta, K = 3534000000000,1000,350,28
    assert D>=442 and 3**D < 2**1586
    support_power = 2*D-delta-K-1586
    assert support_power == 36 and window.X_HI+F(1,2**support_power)<1
    x = delta+1-max_deviation
    g = F(x*x,4*(D-q)+2*x)
    assert g>33*F(7,10)  # ln(2) < 7/10, so 2 exp(-g) < 2^-32.
    old_tail,new_tail = ceil_tail_width(D0-16544),ceil_tail_width(D0-D)
    old_H = (w/2+F(1,2**999))*(2*(1600+old_tail)+1)
    new_H = (w/2+F(1,2**34))*(2*(delta+new_tail)+1)
    assert new_H+F(3,20)<old_H
    return dict(D0=D0, prefix_length=D, prefix_mask=delta, tail_offset_power=K,
                interval="(23911/32768, 23915/32768]", prefix_words=len(words),
                normalized_prefix_weight=str(mass), max_prefix_deviation=max_deviation,
                conditional_tail_degree=2*(D-q), conditional_tail_cut=x,
                chernoff_exponent_lower=str(g), continuation_offset_lt=f"2^-{support_power}",
                old_suffix_mask=old_tail,new_suffix_mask=new_tail,
                H0_new=str(new_H),H0_absolute_saving_gt="3/20")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
