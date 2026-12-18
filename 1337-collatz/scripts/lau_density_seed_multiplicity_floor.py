#!/usr/bin/env python3
"""Enclose floor(Q log2(3)) for the weighted all-short H24 seed."""
import argparse
from fractions import Fraction as F
import json


def ln_bounds(x, terms=100):
    """Bound log((1+x)/(1-x)) by an exact sum and geometric remainder."""
    assert 0 < x < 1 and terms >= 1
    low = 2 * sum((x**(2*j+1)/(2*j+1) for j in range(terms)), F(0))
    error = 2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    return low, low+error


def certificate(k, width, charge, loss_bits):
    assert min(k, width, charge, loss_bits) > 0
    Q = (k-1)*width-k-2*charge
    assert Q > 0
    a,b = ln_bounds(F(1,2))
    c,d = ln_bounds(F(1,3))
    low,high = Q*a/d,Q*b/c
    q = low//1
    assert q == high//1
    old = k-1-loss_bits+1054*Q//665
    new = k-1-loss_bits+q
    assert old < new < (k-1)*(2*width+1)
    return dict(k=k, width=width, charge=charge, loss_bits=loss_bits,
                atanh_terms=100, Q=Q, floor_Q_log2_3=q,
                R_old=old, R_new=new, exponent_saving=new-old)


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--k",type=int,default=2626459757765)
    p.add_argument("--width",type=int,default=4203699936)
    p.add_argument("--charge",type=int,default=80)
    p.add_argument("--loss-bits",type=int,default=10)
    print(json.dumps(certificate(**vars(p.parse_args())),indent=2))
