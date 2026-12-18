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

@lru_cache(maxsize=3)
def table(rank=Fraction(8)):
    assert rank in (8, 1, Fraction(3,4))
    src = getsource(core.verify_module_3_lowered_n0)
    body = src[src.index("        n_iv = Iv.from_int(n_int)"):src.index("        logn_dec_hi =")]
    assert body.count("Iv.from_int(8)")==2
    replace = "Iv.from_int(1)" if rank==1 else "Iv.from_frac(Fraction(3,4))"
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

def upper(n, old, rank=Fraction(8)):
    assert n >= MINIMUM
    if n >= STOP:
        return old(n)
    starts, heights = table(rank)
    i = bisect_right(starts, n)-1
    assert i >= 0
    v = core.Iv.from_frac(core.Fraction(heights[i], DENOM))
    ref = old(n)
    return v if v.le_iv(ref) else ref

if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--rank",type=Fraction,default=Fraction(8))
    rank=cli.parse_args().rank
    x,y=table(rank)
    print(json.dumps(dict(minimum=MINIMUM, stop=STOP, rank=str(rank), rows=len(x), scale=DENOM,
                          starts=x, upper=y),indent=2))
