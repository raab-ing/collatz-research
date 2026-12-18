#!/usr/bin/env python3
"""Reprice exact pairs with 144-bit ceilings at nominal width 617121039, selector period 225708124816."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import SimpleNamespace, FunctionType

import lau_density_indexed_overlap_617121160 as base
from lau_density_indexed_overlap_617121160 import F, UNIT


D,K,J,L=225708124816,159293438346,496059200,617121039
TOP,LAST=328406441759216829803812848111600425,3516023649609682634919531
H0=144131224830


S=2**144

def ceil(q):
    return -floor(-q)

def price(y, ln_hi):
    x=ceil(y*ln_hi*S/UNIT)
    assert 0<=x<=7*S
    term=total=S
    for j in range(1,66):
        term=-(-term*x//(j*S))
        total+=term if j<=64 else 2*term
    return F(total,S)


def replay(seed):
    scope=dict(vars(base), D=D,K=K,J=J,L=L,TOP=TOP,LAST=LAST)
    scope["factor_function"]=FunctionType(base.factor_function.__code__,scope)
    old="        assert 1 <= j0 <= j1 < v\n        cnt = j1-j0+1"
    new="        j1 = min(v, j1)\n        assert 1 <= j0 and 0 <= j1 <= v\n        cnt = max(0, j1-j0+1)"
    def source(fn):
        src=inspect.getsource(fn)
        if fn is base.anchor.certificate:
            assert src.count(old)==1
            return src.replace(old,new)
        return src
    scope["inspect"]=SimpleNamespace(getsource=source)
    src=inspect.getsource(base.reconstruct)
    key="-(-y*BINS//UNIT)"
    assert src.count(key)==1
    exec(src.replace(key,"y"),scope)
    counts,first=scope["reconstruct"](seed)
    assert sum(n for _,n in counts)==K-5
    lo=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(72))
    hi=lo+F(8,3*145*2**145)
    ln_hi=F(ceil(hi*S),S)
    delta=F(seed["tail_charged_gate_floor"])
    assert delta==F(40693114797717903359,2**79)
    r0=F(3**67,4900000000*2**74)
    x=delta*lo
    v=F(ceil(2**160/(r0*sum(x**j/factorial(j) for j in range(25)))),2**160)
    prices=[(n,1+v*price(y,ln_hi)) for y,n in counts]
    zs=[(n,C,floor(2**100/C)) for n,C in prices]
    B=sum(n*z for n,C,z in zs)
    T=sum(n*C*z*z for n,C,z in zs)
    xi=F(3,2)*F(13370,10000)*r0*r0
    K_lo=F(24952674,10**9)/F(10301707,10000)
    assert K_lo>F(1,2**16) and xi>2
    assert K_lo*(xi-F(1,2**32))>F(3,2**16)
    z_min,z_max=min(z for _,_,z in zs),max(z for _,_,z in zs)
    def row(reserve,scale,fee):
        cap=(1-v-reserve)*2**465*scale**2/T
        H=isqrt(floor(cap))
        H-=int(H*H==cap)
        assert H*H<cap<=(H+1)**2
        assert 0<H*z_min<=H*z_max<2**228*scale
        assert H*z_min*2**240>=2**232*scale
        gain=2*(F(H*B,2**232*scale)-F((K-5)*H0,2**64))
        save=floor(gain)-1
        assert save>0 and (gain-save)*2**240>4*(K-5)+fee
        return dict(H=H,scale=scale,reserve=str(reserve),log_gain_over_M_gt=save)
    return dict(k=K,J=J,width=L-64,exact_prices=len(zs),weighted_sum=B,
                first_price_upper_1e9=floor((1+v*price(first*UNIT,ln_hi))*10**9)+1,
                run=row(F(512,2**48),1,1),unfiltered=row(F(1,2**144),2**80,112))

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121039.json"
    payload=json.loads(path.read_text())
    assert int(payload["propagation"]["d0"]) == D
    print(json.dumps(replay(payload["seed"]),indent=2))
