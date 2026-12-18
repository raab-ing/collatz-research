#!/usr/bin/env python3
"""Refine the indexed overlap grid at nominal width 617121050."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as old
from lau_density_exact_pair_price import price_exponential
from lau_density_indexed_overlap_617121160 import F, UNIT

K, J, L = 159185413514, 496010996, 617121050
TOP, LAST = 328275906705020334118473283895606575, 3516023725419097106952830
Z = 2**100
S = F(1,2**64)


def log_bounds(z):
    n = 90
    p = 2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return p,p+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def certificate(seed):
    qexp=(K-2)*(L-64)-K-206
    f=155701421003014600442
    assert qexp==98236659184157749112 and K-2-48+f==155701421162200013906
    l2,u2=log_bounds(F(1,3))
    l3,u3=log_bounds(F(1,2))
    Y=qexp*l3-f*u2
    assert 0<Y<qexp*u3-f*l2<l2
    power=F(floor(2**60*sum(Y**i/factorial(i) for i in range(33))),2**60)
    assert power>F(19278,10000)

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
    cap=(1-v-S/2**48)*2**465/T
    H=isqrt(cap.numerator//cap.denominator)
    assert H*H<=cap<(H+1)**2
    assert 0<H*min(z for n,c,z in zs) and H*max(z for n,c,z in zs)<2**228
    # M vastly exceeds the overlap grid: 2*3^ell > 2^ell > 2^240.
    assert L-64>240
    s_actual=2**48*(1-v-H*H*T/2**465)
    assert s_actual>=S
    a=F(3,2)*power*r*r
    fee=F(floor(C*10**9)+1,10**9)
    assert C<fee<F(17,8)
    f=S*a/2
    assert f>F(1,2**100)
    width=((s_actual-(f+F(1,2**100))/a)/(2**48*fee)-F(3,2**145))*2**150
    w=floor(width)
    if w==width:
        w-=1
    assert 0<w<2**146 and w<width<=w+1
    assert a*(s_actual-2**48*fee*(F(w,2**150)+F(3,2**145)))>f+F(1,2**100)
    old_h=12015401214743159070360801
    old_cap=(1-v-F(1,2**88))*2**401/T
    assert old_h*old_h<=old_cap<(old_h+1)**2
    assert B==15858590853075437462420105404539109833254
    old_alpha=F(19406011,1048576)
    # The old filtered seed is exactly 2^24 times the new seed.
    assert old_alpha*2**24<2**100
    gain=2*B*(F(H,2**232)-F(old_h,2**200))
    units=floor(gain*2**120)-1
    assert units>0 and (gain-F(units,2**120))*2**240>4*(K-5)+100
    old_w=F(27476472463545157453,2**150)
    assert (F(units,2**120)-2*old_w)*2**240>2*803718000004
    # Keep the actually certified residual for unfiltered cohorts.
    alpha=F(floor(2**20*a*s_actual/f)-1,2**20)
    unfiltered=f*alpha
    assert 2-F(1,2**20)<=alpha<2**16
    assert a*s_actual>unfiltered+F(1,2**100)
    assert 21*unfiltered*scale<1
    return dict(unfiltered_multiplier=str(alpha),B=B,keys=len(counts),H=H,scaled_reserve=str(S),power=str(power),
                seed=str(f),prefix_numerator=w,prefix_bits=150,
                prefix_price=str(fee),net_log_gain_in_units_M_over_2_120=units)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121050.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
