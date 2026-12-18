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

K, J, L = 159148620381, 496011036, 617121100
TOP, LAST = 328231426488444339186003496382605418, 3516024019843274022750411
Z = 2**40
P = 24


def log_bounds(z):
    n = 90
    p = 2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return p,p+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def certificate(seed):
    qexp=(K-2)*(L-64)-K-206
    f=155665445750748095379
    assert qexp==98213961327110572057 and K-2-48+f==155665445909896715710
    l2,u2=log_bounds(F(1,3))
    l3,u3=log_bounds(F(1,2))
    Y=qexp*l3-f*u2
    assert 0<Y<qexp*u3-f*l2<l2
    power=F(floor(2**60*sum(Y**i/factorial(i) for i in range(33))),2**60)
    assert power>F(19958,10000)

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
    scale = 85*sum(F(1,32**j) for j in range(32))*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    rows = []
    for w in [None]:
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
        sf0 = F(3,2)*s*power*r*r
        sf = F(floor(sf0*10000)-1,10000)
        assert (sf0-sf)*2**14 > 1
        beta = floor(sf*scale*10**9)
        assert sf*scale>F(beta,10**9)>0 and 21*beta<2*10**9
        gain = 2*(F(h*B,2**(104+P))-F((K-5)*4748801355343,2**64))
        units = floor(gain)-1
        assert units>0 and (gain-units)*2**145>4*(K-5)+40
        assert 2**40*beta>41175763
        rows.append([None if w is None else str(w),old_h,h,str(s),str(sf),beta,units])
    assert first < F(1,15) and 3*8**15 < 9**15
    s_actual=2**48*(1-v-h*h*T/2**(209+2*P))
    assert s_actual >= s
    a=F(3,2)*power*r*r
    # Pay a conservative one deletion at R>=100, using the same height.
    price=F(floor(C*10**9)+1,10**9)
    assert C<price<F(17,8)
    widths=[]
    for seed in [sf,sf/2]:
        limit=(s_actual-(seed+F(1,2**100))/a)/(2**48*price)-F(3,2**145)
        W=floor(limit*2**80)
        if W == limit*2**80:
            W-=1
        assert 0 < W < 2**76 and W < limit*2**80 <= W+1
        assert a*(s_actual-2**48*price*(F(W,2**80)+F(3,2**145))) > seed+F(1,2**100)
        widths.append([W,str(seed)])
    uniform = floor(sf*scale*(1+F(2663507662498,10**15))*10**15)
    assert uniform>0
    return dict(B=B,keys=len(counts),first_saving=str(first),overlap_bits=P,rows=rows,
                prefix_bits=80,widths=widths,power=str(power),prefix_price=str(price),uniform_mul_10_15=uniform)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121100.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
