#!/usr/bin/env python3
"""Maximize each matched filtered overlap at strictly positive reserve."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as old
from lau_density_exact_pair_price import price_exponential
from lau_density_indexed_overlap_617121160 import F, UNIT

K, J, L = 159126550944, 496011061, 617121130
TOP, LAST = 328204746144927009367412899643590844, 3516024187918426818492493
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
    T = sum(n*c*z*z for n,c,z in zs)
    C = 1+v*price_exponential(first*UNIT)
    scale = F(33825,33824)*85*F(1057,1024)*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    assert F(17665,10000)**1000 < 2**821
    rows = []
    for w in [None,*map(lambda e:F(1,2**e),range(38,48)),F(5,4*2**40)]:
        debit = 0 if w is None else C*(w+F(3,2**145))
        cap = (1-v-debit)*2**209/T
        h = isqrt(cap.numerator//cap.denominator)
        if h*h == cap:
            h -= 1
        assert h*h < cap <= (h+1)**2
        assert min(z for n,c,z in zs)>0 and h*max(z for n,c,z in zs)<2**100
        net = (1-v-debit-h*h*T/2**209)*2**48
        s = F(floor(net*10**8),10**8)
        assert net >= s > 0
        sf0 = F(3,2)*s*F(17665,10000)*r*r
        sf = F(floor(sf0*10000)-1,10000)
        assert (sf0-sf)*2**14 > 1
        beta = floor(sf*scale*10**9)
        assert sf*scale>F(beta,10**9)>0 and 21*beta<2*10**9
        gain = 2*(F(h*B,2**104)-F((K-5)*935701258825,2**64))
        scaled = 1000*(gain//1000)
        assert (gain-scaled)*2**145>4*(K-5)
        assert 2**40*beta>36444915 and scaled>1000
        rows.append([None if w is None else str(w),str(s),h,str(sf),beta,scaled-1])
    uniform = floor(rows[0][-2]*(1+F(2661362,10**9)))
    assert uniform>0 and 2**40*uniform>36444915
    return dict(B=B,keys=len(counts),first_saving=str(first),rows=rows,uniform_mul_10_9=uniform)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121130.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
