#!/usr/bin/env python3
"""Reconstruct exact adjacent-pair prices at nominal width 617121150."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as old
from lau_density_exact_pair_price import price_exponential
from lau_density_indexed_overlap_617121160 import F, UNIT

K, J, L = 159111831064, 496011077, 617121150
TOP, LAST = 328186950882922821387739572925906855, 3516024314267450938547991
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
    vals = [(n, Z//(1+v*price_exponential(y))) for y,n in counts]
    B = sum(n*z for n,z in vals)
    reserve = F(512,2**48)
    cap = (1-v-reserve)*2**169/B
    h = isqrt(cap.numerator//cap.denominator)
    if h*h == cap:
        h -= 1
    assert h*h < cap <= (h+1)**2
    assert min(z for n,z in vals)>0 and h*max(z for n,z in vals)<2**100
    gain = 2*(F(h*B,2**104)-F((K-5)*2343343294463,2**64))
    save = 1000*(gain//1000)
    assert save>0 and (gain-save)*2**145>4*(K-5)
    c = 1+v*price_exponential(first*UNIT)
    assert F(16852,10000)**1000 < 2**753
    scale = 85*F(1057,1024)*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    rows = []
    for e in [None,*range(39,48)]:
        net = 512-(0 if e is None else c*(F(1,2**e)+F(6,2**145))*2**48)
        if net <= 0:
            rows.append([e,-floor(-net*1000),None,None])
            continue
        s = F(floor(net*1000),1000)
        f = F(3,2)*s*F(16852,10000)*r*r
        sf = F(floor(f*10000)-1,10000)
        assert (f-sf)*2**14>1
        beta = floor(sf*scale*10**9)
        assert sf*scale>F(beta,10**9)>0
        rows.append([e,str(s),str(sf),beta])
    uniform=floor(rows[0][-1]*(1+F(2661362,10**9)))
    assert uniform>=34766575
    return dict(pair_values=len(counts), pairs=K-5, first_saving=str(first),
                h=h,B=B,log2_denominator_saving_over_M_gt=save,
                rows=rows,uniform_mul_10_9=uniform)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121150.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
