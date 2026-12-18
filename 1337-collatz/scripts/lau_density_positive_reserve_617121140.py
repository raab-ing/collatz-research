#!/usr/bin/env python3
"""Maximize the unfiltered indexed overlap subject to a positive directed reserve."""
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
    assert B == 6809602137603723032396
    T = sum(n*c*z*z for n,c,z in zs)
    scale = F(33825,33824)*85*F(1057,1024)*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    assert F(15357,10000)**1000 < 2**619
    cap=(1-v)*2**209/T
    h=isqrt(cap.numerator//cap.denominator)
    if h*h==cap:
        h-=1
    assert h*h<cap<=(h+1)**2
    assert min(z for n,c,z in zs)>0 and h*max(z for n,c,z in zs)<2**100
    net=(1-v-h*h*T/2**209)*2**48
    lo=floor(net*10**6)
    assert net>F(lo,10**6)>0
    before=F(3,2)*F(lo,10**6)*F(15357,10000)*r*r
    f=F(floor(before*10**6)-1,10**6)
    assert before-f>F(1,2**20)
    beta=floor(f*scale*10**9)
    uniform=floor(beta*(1+F(2661362,10**9)))
    assert f*scale*10**9>beta>0 and 21*beta<2*10**9
    assert 0<uniform<3960401 and 3960401<uniform*2**20
    former=74174147323203
    gain=2*F((h-former)*B,2**104)
    scaled=floor(gain*2**48)
    assert scaled>1 and (gain-F(scaled,2**48))*2**145>4*(K-5)
    assert F(2**145,2**48)>20
    return dict(B=B,former_h=former,h=h,reserve_floor_million=lo,seed_factor=str(f),
                beta=beta,uniform=uniform,net_log2_gain_over_M_mul_2_48_gt=scaled-1)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121140.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
