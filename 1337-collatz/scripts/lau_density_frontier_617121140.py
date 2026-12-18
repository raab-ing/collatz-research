#!/usr/bin/env python3
"""Optimize the weighted overlap separately for each cutoff on §441."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as old
from lau_density_exact_pair_price import price_exponential
from lau_density_indexed_overlap_617121160 import F, UNIT

K, J, L = 159119933120, 496011069, 617121140
TOP, LAST = 328196745676931796556599100543679305, 3516024234051295980346885
Z = 2**40


def certificate(seed):
    scope = dict(vars(old), K=K, J=J, L=L, TOP=TOP, LAST=LAST)
    code = old.factor_function.__code__
    scope["factor_function"] = FunctionType(code, scope)
    source = inspect.getsource(old.reconstruct)
    key = "-(-y*BINS//UNIT)"
    assert source.count(key) == 1
    exec(source.replace(key, "y"), scope)
    counts, first = scope["reconstruct"](seed)
    ln_lower = 2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(24))
    assert ln_lower+F(2,49*2**49)*F(4,3) < F(109861228867,10**11)
    delta = F(seed["tail_charged_gate_floor"])
    r = F(3**67,4900000000*2**74)
    x = delta*ln_lower
    v = 1/(r*sum(x**j/factorial(j) for j in range(17)))
    vals = [(n, 1+v*price_exponential(y)) for y,n in counts]
    zs = [(n,c,Z//c) for n,c in vals]
    B = sum(n*z for n,c,z in zs)
    old_h = 74174147321603
    assert B == 6809602137603723032396
    T = sum(n*c*z*z for n,c,z in zs)
    C = 1+v*price_exponential(first*UNIT)
    scale = F(33825,33824)*85*F(1057,1024)*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    assert F(15357,10000)**1000 < 2**619
    rows = []
    for w,s in [(None,64),(F(1,2**42),64),(F(1,2**41),64),(F(1,2**40),64),
                (F(5,4*2**40),8),(F(11,8*2**40),8)]:
        debit = 0 if w is None else C*(w+F(6,2**145))
        cap = (1-v-debit-F(s,2**48))*2**209/T
        h = isqrt(cap.numerator//cap.denominator)
        if h*h == cap:
            h -= 1
        assert h*h < cap <= (h+1)**2
        assert min(z for n,c,z in zs)>0 and h*max(z for n,c,z in zs)<2**100
        sf0 = F(3,2)*s*F(15357,10000)*r*r
        sf = F(floor(sf0*10000)-1,10000)
        assert (sf0-sf)*2**14 > 1
        beta = floor(sf*scale*10**9)
        assert sf*scale>F(beta,10**9)>0 and 21*beta<2*10**9
        gain = 2*F((h-old_h)*B,2**104)
        scaled = floor(gain*2**48)
        assert (gain-F(scaled,2**48))*2**145>4*(K-5)
        rows.append([None if w is None else str(w),s,h,str(sf),beta,scaled])
    assert all(row[-1]>0 for row in rows[:-1]) and rows[-1][-1]<0
    uniform = floor(rows[0][-2]*(1+F(2661362,10**9)))
    assert 0 < uniform < 41593296
    # Reserve-preserving cost of widening by giving up overlap: the
    # effective exponent penalty per extra unit of cutoff exceeds this factor.
    assert F(B*2**104)*C > 400000*old_h*T
    return dict(B=B,old_h=old_h,rows=rows,uniform_mul_10_9=uniform)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121140.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
