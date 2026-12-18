#!/usr/bin/env python3
"""Refine the matched overlap root on a dyadic grid, spending half the old residual."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as old
from lau_density_exact_pair_price import price_exponential
from lau_density_indexed_overlap_617121160 import F, UNIT

K, J, L = 159134653799, 496011052, 617121120
TOP, LAST = 328214541906613003233240449675894869, 3516024107702271860291387
Z = 2**40
P = 24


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
    T = sum(n*c*z*z for n,c,z in zs)
    C = 1+v*price_exponential(first*UNIT)
    scale = F(33825,33824)*85*F(1057,1024)*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    assert F(14772,10000)**1000 < 2**563
    rows = []
    for w in [None,*map(lambda e:F(1,2**e),range(32,48)),F(5,4*2**40)]:
        debit = 0 if w is None else C*(w+F(3,2**145))
        cap = (1-v-debit)*2**209/T
        h = isqrt(cap.numerator//cap.denominator)
        if h*h == cap:
            h -= 1
        assert h*h < cap <= (h+1)**2
        assert min(z for n,c,z in zs)>0 and h*max(z for n,c,z in zs)<2**100
        old_h = h
        old_net = (1-v-debit-h*h*T/2**209)*2**48
        s = F(floor(old_net*10**10/2),10**10)
        assert old_net > s > 0
        cap_dyadic = (1-v-debit-s/2**48)*2**(209+2*P)/T
        h = isqrt(cap_dyadic.numerator//cap_dyadic.denominator)
        assert h*h <= cap_dyadic < (h+1)**2
        assert h > old_h*2**P and h*max(z for n,c,z in zs)<2**(100+P)
        sf0 = F(3,2)*s*F(14772,10000)*r*r
        sf = F(floor(sf0*10000)-1,10000)
        assert (sf0-sf)*2**14 > 1
        beta = floor(sf*scale*10**9)
        assert sf*scale>F(beta,10**9)>0 and 21*beta<2*10**9
        gain = 2*(F(h*B,2**(104+P))-F((K-5)*1804569025028,2**64))
        units = floor(gain)-1
        assert units>0 and (gain-units)*2**145>4*(K-5)+40
        assert 2**40*beta>30476376
        rows.append([None if w is None else str(w),old_h,h,str(s),str(sf),beta,units])
    uniform = floor(rows[0][-2]*(1+F(2663046990501,10**15))*10**6)
    return dict(B=B,keys=len(counts),first_saving=str(first),overlap_bits=P,rows=rows,uniform_mul_10_15=uniform)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121120.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
