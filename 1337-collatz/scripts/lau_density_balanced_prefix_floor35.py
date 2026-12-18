#!/usr/bin/env python3
"""Directed Gaussian rank-moment cap for the finite L2 mixing head."""
from bisect import bisect_right
from functools import lru_cache
from inspect import getsource
import json
import argparse
from fractions import Fraction
import lau_density_grand33 as core

MINIMUM = 2**35
STOP = 2**44
DENOM = 10**7

@lru_cache(maxsize=4)
def table(rank=Fraction(8)):
    assert rank in (8, 1, Fraction(3,4), Fraction(0))
    src = getsource(core.verify_module_3_lowered_n0)
    body = src[src.index("        n_iv = Iv.from_int(n_int)"):src.index("        logn_dec_hi =")]
    assert body.count("Iv.from_int(8)")==2
    if rank==0:
        for a,b in [
           ("(Iv.from_int(8) * N_lo_iv * logn_iv).sqrt()", "Iv.from_int(64) * logn_iv"),
           ("(Iv.from_int(8) * N_up_iv * logn_iv).sqrt()", "Iv.from_int(64) * logn_iv"),
           ("        assert h_lo_iv.ge_iv(Iv.from_int(64) * logn_iv)\n", ""),
        ]:
            assert body.count(a)==1
            body=body.replace(a,b)
    elif rank!=8:
        body=body.replace("Iv.from_int(8)",f"Iv.from_frac(Fraction({rank.numerator},{rank.denominator}))")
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
        C = scope["cover"](V(n, 0, r, 0), 51, F(62,25), F(1,100000), F(2))
        z = (V.from_int(DENOM)*C).ceil_hi_int()
        assert F(z, DENOM) < 2
        starts.append(n)
        heights.append(z)
        n = r
    return tuple(starts), tuple(heights)

@lru_cache(maxsize=1)
def blended():
    inner, outer = Fraction(0), Fraction(1)
    x,a=table(inner)
    y,b=table(outer)
    assert x==y
    V,F=core.Iv,Fraction
    n0=V.from_int(MINIMUM)
    # Guards for the truncated Gaussian moment, largest normalized
    # width at minimum n, all have explicit monotone tails.
    Mlo=V.from_frac(F(3,2))*n0-V.from_int(1)
    Nup=V.from_frac(F(8,5))*n0+V.from_int(41)
    logn=core.iv_ln(n0)
    assert ((Nup*logn).sqrt()+V.from_int(24)).lt(Mlo/V.from_int(1000))
    assert (V.from_int(22)/Mlo.sqrt()).lt(V.from_frac(F(1,10000)))
    assert ((V.from_int(64)*logn+V.from_int(1))/(Mlo*logn).sqrt()).lt(V.from_frac(F(1,500)))
    assert core.PI_IV.gt(V.from_frac(F(157,50)))
    assert F(1001,1000)**2*(1+F(2,2**17))**2 < F(157,50)*F(57,100)**2
    assert (F(57,100)+F(1,10000))/(1-F(1,500))<F(23,40)
    assert F(1001,1000)**4*(1-F(4,10**6))*(1-F(1,24*2**34))**4>1
    bounds=[]
    for n,i,o in zip(x,a,b):
        v=V.from_int(n)
        assert i<=o
        eps=(V.from_frac(F(23,40))/core.iv_ln(v).sqrt()).hi_iv()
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
    if n<7*2**33: return v
    b=old(n)
    return v if v.le_iv(b) else b


if __name__=="__main__":
    x,y=blended()
    print(json.dumps(dict(minimum=MINIMUM,stop=STOP,inner="ceil(64 log n)",outer="ceil(sqrt(N log n))",rows=len(x),
                          scale=DENOM,starts=x,upper=y),indent=2))
