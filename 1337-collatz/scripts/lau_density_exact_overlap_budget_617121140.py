#!/usr/bin/env python3
"""Recover exact quadratic overlap slack at the matched §437 width."""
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
    cap = (1-v-F(512,2**48))*2**169/B
    h = isqrt(cap.numerator//cap.denominator)
    if h*h == cap:
        h -= 1
    assert h*h < cap <= (h+1)**2
    assert min(z for n,c,z in zs)>0 and h*max(z for n,c,z in zs)<2**100
    gain = 2*(F(h*B,2**104)-F((K-5)*801242696984,2**64))
    save = 1000*(gain//1000)
    assert save>0 and (gain-save)*2**145>4*(K-5)
    T = sum(n*c*z*z for n,c,z in zs)
    assert 0 < T < Z*B
    sigma = (1-v-h*h*T/2**209)*2**48
    slack = h*h*(Z*B-T)/2**161
    assert sigma > 512
    c = 1+v*price_exponential(first*UNIT)
    assert F(15357,10000)**1000 < 2**619
    scale = 85*F(1057,1024)*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    rows = []
    for w in [None,F(9,8*2**40),F(5,4*2**40),F(11,8*2**40),F(3,2*2**40),F(2,2**40),F(5,2**41),F(11,2**42),F(23,2**43),F(1,2**38),*map(lambda e:F(1,2**e),range(40,48))]:
        net = sigma-(0 if w is None else c*(w+F(6,2**145))*2**48)
        if net <= 0:
            rows.append([str(w),-floor(-net*1000),None,None])
            continue
        s = F(floor(net*1000),1000)
        f = F(3,2)*s*F(15357,10000)*r*r
        sf = F(floor(f*10000)-1,10000)
        assert (f-sf)*2**14>1
        beta = floor(sf*scale*10**9)
        assert sf*scale>F(beta,10**9)>0 and 21*beta<2*10**9
        rows.append([None if w is None else str(w),str(s),str(sf),beta])
    u = rows[0][-1]*(1+F(2661362,10**9))
    uniform = floor(u)
    assert u > uniform > 31682308 and 21*uniform<2*10**9
    assert uniform>=34766575
    return dict(pair_values=len(counts), pairs=K-5, first_saving=str(first),
                h=h,B=B,log2_denominator_saving_over_M_gt=save,reserve_lo_milli=floor(1000*sigma), exact_charge_saving_lo_milli=floor(1000*slack),
                rows=rows,uniform_mul_10_9=uniform)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121140.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
