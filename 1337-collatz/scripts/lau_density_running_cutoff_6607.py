#!/usr/bin/env python3
"""Replay the matched running-clock comparisons for the indexed width."""
from fractions import Fraction as F
from math import isqrt
import json


def log_interval(z):
    n = 24
    lo = 2 * sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return lo, lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def replay():
    lo2, hi2 = F("0.693147180559"), F("0.693147180560")
    eta, divisor = F("0.287682072451"), F(6607, 40)
    b2, B2 = log_interval(F(1, 3))
    b43, _ = log_interval(F(1, 7))
    assert lo2 < b2 < B2 < hi2 and b43 > eta
    assert lo2 > F(1, 2) and hi2 < 1
    assert F(199, 2**199) < F(1, 2**160)
    assert divisor * lo2 > 1
    assert 2**49 > 1000
    eps = F("6.936e-18")
    rows = []
    for q, C, C0, linear, saved in [
            (1, 170, F("169.8074"), F("3.4881"), 0),
            (3, 439, F("438.9456"), F("10.46"), 1)]:
        sub = (C-C0)*divisor*lo2-(q/eta+C0/2**80)*hi2+saved
        lin = 1000*(linear-q/eta-eps)-(q/eta+eps)*hi2+saved
        assert sub > F(1, 50000) and lin > 0
        rows.append(dict(q=q,sublinear_margin_floor_1e9=sub*10**9//1,
                         linear_margin_floor_1e6=lin*10**6//1))
    # Exact, representative strict cap example; both arguments have log2 L = 200.
    L=2**200
    T=L*199
    j_new=isqrt((1600*T)//(6607**2))
    j_old=isqrt(T//180**2)
    assert j_new>j_old+1
    alpha=(divisor/180)**2
    assert alpha < F(843,1000)
    return dict(divisor=str(divisor),min_log2_L=200,rows=rows,saturation_ratio=str(alpha),
                sample=dict(L=str(L),old=str(j_old),new=str(j_new)))


if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
