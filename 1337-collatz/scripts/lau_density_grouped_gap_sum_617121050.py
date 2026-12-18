#!/usr/bin/env python3
"""Aggregate low-loss grouped rejection intersections at nominal width 617121050."""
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
    endpoint = "return sorted(counts.items()),F(point(1),UNIT)"
    assert source.count(endpoint) == 1
    grouped = """    size=(J-2)//4
    breaks=sorted({0,size}|{(c-o)//4 for c in cuts for o in range(4)
                              if 0<(c-o)//4<size})
    def block(j):
        return tuple(point(3+4*j+o) for o in range(4))
    runs=[]
    for l,r in zip(breaks,breaks[1:]):
        y=block(l)
        assert block(r-1)==y
        runs.append((r-l,y))
    assert sum(n for n,y in runs)==size
"""
    patch=source.replace(key,"y").replace("    "+endpoint,grouped+"    "+endpoint+",runs")
    exec(patch,scope)
    counts,first,runs=scope["reconstruct"](seed)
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
    assert H==51605755265640541246925404588212101
    assert w==104112211995
    alpha=F(floor(2**20*a*s_actual/f)-1,2**20)
    assert alpha==F(2215579,1048576)
    assert a*s_actual>f*alpha+F(1,2**100) and 21*f*alpha*scale<1
    assert J<L-64 and 6<=J
    beta=F(0)
    positive=0
    first_beta=None
    for n,y in runs:
        gamma=F(floor((1-v*price_exponential(sum(y)))*2**40),2**40)
        if gamma<=0:
            continue
        positive+=n
        pair=(y[0]+y[1],y[2]+y[3])
        local=[Z//(1+v*price_exponential(t)) for t in pair]
        lower=[F(H*z,2**232)-F(1,2**239) for z in local]
        assert min(lower)>0
        credit=gamma*(lower[0]*lower[1])**2/4
        if first_beta is None:
            first_beta=credit
        beta+=n*credit
    assert first_beta>0 and positive>1
    H_single=51605755265640541246933099173323190
    lim=H*H+beta*2**465/T
    h_new=isqrt(lim.numerator//lim.denominator)
    assert H_single<h_new and h_new*h_new<=lim<(h_new+1)**2
    assert h_new*max(z for n,c,z in zs)<2**228
    gain=2*F((h_new-H_single)*B,2**232)
    units=floor(gain*2**120)-1
    assert units>0 and (gain-F(units,2**120))*2**240>4*(K-5)
    return dict(total_groups=sum(n for n,y in runs),runs=len(runs),positive_groups=positive,
                H_base=H,H_single=H_single,H_new=h_new,added_grid_units=h_new-H_single,
                grouped_credit_floor_over_2_128=floor(beta*2**128),
                log_gain_in_units_M_over_2_120=units)



if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "results"
    seed=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121050.json").read_text())["seed"]
    print(json.dumps(certificate(seed),indent=2))
