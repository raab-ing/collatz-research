#!/usr/bin/env python3
"""Tight locally uniform balanced-prefix bounds for the finite L2 chain."""
from bisect import bisect_right
from functools import lru_cache
from inspect import getsource
import json
import argparse
from fractions import Fraction
import lau_density_grand33 as core

MINIMUM = 7 * 2**33
STOP = 2**44
DENOM = 10**7

@lru_cache(maxsize=4)
def table(rank=Fraction(8)):
    assert rank in (8, 1, Fraction(3,4), Fraction(4,25))
    src = getsource(core.verify_module_3_lowered_n0)
    body = src[src.index("        n_iv = Iv.from_int(n_int)"):src.index("        logn_dec_hi =")]
    assert body.count("Iv.from_int(8)")==2
    replace = f"Iv.from_frac(Fraction({rank.numerator},{rank.denominator}))"
    if rank!=8:
        body=body.replace("Iv.from_int(8)",replace)
    code = (
        "def cover(n_iv, c_q, c_r, eps, target_C):\n"
        + "    c0_iv, C0_iv, one = Iv.from_frac(c0_OFF), Iv.from_frac(C0_OFF), Iv.from_int(1)\n"
        + "\n".join(line[4:] for line in body.splitlines()[1:])
        + "\n    return C_cond_iv\n"
    )
    scope = dict(vars(core))
    exec(compile(code, "<balanced-prefix dyadic bins>", "exec"), scope)
    V, F = core.Iv, core.Fraction
    starts, heights = [], []
    n = MINIMUM
    while n < STOP:
        # 128 pieces per dyadic octave, clipped at the top.
        step = 1 << (n.bit_length()-8)
        r = min(STOP, n+step)
        C = scope["cover"](V(n, 0, r, 0), 46, F(59, 25), F(1, 5000), F(2))
        z = (V.from_int(DENOM)*C).ceil_hi_int()
        assert F(z, DENOM) < 2
        starts.append(n)
        heights.append(z)
        n = r
    return tuple(starts), tuple(heights)

@lru_cache(maxsize=1)
def blended():
    inner, outer = Fraction(4,25), Fraction(1)
    x,a=table(inner)
    y,b=table(outer)
    assert x==y
    V=core.Iv
    bounds=[]
    for n,i,o in zip(x,a,b):
        v=V.from_int(n)
        assert i<=o
        # B^2 >= sqrt(2*pi*N); at most 3 sqrt(N log n) retained
        # outer choices, with probability <= 2 n^(-8/25) outside
        # the narrower rank window. Envelope decreases with n.
        eps=(V.from_int(6)/V.from_int(6).sqrt()*core.iv_ln(v).sqrt()*
             core.iv_pow_frac(v, -2*inner)).sqrt().hi_iv()
        assert eps.lt(V.from_frac(Fraction(1,12)))
        z=(V.from_int(i)+eps*V.from_int(o-i)).ceil_hi_int()
        bounds.append(z)
    return x,tuple(bounds)


def upper(n, old):
    assert n>=MINIMUM
    if n>=STOP:
        return old(n)
    x,y=blended()
    j=bisect_right(x,n)-1
    assert j>=0
    v=core.Iv.from_frac(Fraction(y[j],DENOM))
    b=old(n)
    return v if v.le_iv(b) else b


if __name__=="__main__":
    x,y=blended()
    print(json.dumps(dict(minimum=MINIMUM,stop=STOP,inner="4/25",outer="1",rows=len(x),
                          scale=DENOM,starts=x,upper=y),indent=2))
