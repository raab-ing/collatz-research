#!/usr/bin/env python3
"""Exact overlap scale and denomination gain from the all-short ledger."""
from fractions import Fraction as F
from math import floor, isqrt
from pathlib import Path
import json


def certificate():
    src=Path(__file__).resolve().parents[1]/"results/lau-density-allshort-overlap-ledger-1235020000.json"
    seed=json.loads(src.read_text())["seed"]
    d=seed["relative_ledger"]
    k=int(seed["k"])
    assert k==452104744976 and d["pairs"]==k-5
    n=2**d["dyadic_bits"]
    low=F(int(d["reciprocal_sum_lo"]),n)
    high=F(int(d["reciprocal_sum_hi"]),n)
    assert 0<low<high
    scale=2**48
    budget=F(758,10000)
    numerator=isqrt(floor(2*budget*scale**2/high))-1
    lam=F(numerator,scale)
    assert 0<lam<F(1,16)
    assert lam*lam*high/2<budget
    margin=lam*low-F(23*(k-5),2**30)
    improvement=floor(margin)-1
    assert improvement>0 and margin>improvement+1
    return dict(lambda_numerator=numerator,lambda_dyadic_bits=48,
                reciprocal_sum_lo=str(low),reciprocal_sum_hi=str(high),
                compression_gain_in_M=improvement,
                exponent_gain_in_M=2*improvement)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
