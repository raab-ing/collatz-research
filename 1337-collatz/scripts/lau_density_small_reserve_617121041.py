#!/usr/bin/env python3
"""Replay the small-reserve unfiltered root at the pinned nominal 617121041 row."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as base
from lau_density_indexed_overlap_617121160 import F, UNIT
from lau_density_exact_pair_price import price_exponential

K,J,L=159287782976,496059202,617121041
TOP,LAST=328399605512849360898355807992194545,3516023679286227945098438
H0=4120757258974878931856604996485520
B0=7515526312005329209473844226688683854347

def replay(seed):
    scope=dict(vars(base), K=K,J=J,L=L,TOP=TOP,LAST=LAST)
    scope["factor_function"]=FunctionType(base.factor_function.__code__,scope)
    src=inspect.getsource(base.reconstruct)
    key="-(-y*BINS//UNIT)"
    assert src.count(key)==1
    exec(src.replace(key,"y"),scope)
    counts,first=scope["reconstruct"](seed)
    assert sum(n for y,n in counts)==K-5
    l=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(24))
    assert l+F(2,49*2**49)*F(4,3)<F(109861228867,10**11)
    delta=F(seed["tail_charged_gate_floor"])
    assert delta==F(75502694538608716809,2**80)
    x=delta*2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(24))
    v=1/(F(3**67,4900000000*2**74)*sum(x**j/factorial(j) for j in range(17)))
    C=lambda y: 1+v*price_exponential(y)
    Z=2**100
    zs=[(j,n,floor(Z/C(j))) for j,n in counts]
    B=sum(n*z for j,n,z in zs)
    T=sum(n*C(j)*z*z for j,n,z in zs)
    assert B==B0
    cap=(1-v-F(1,2**112))*2**465/T
    h=isqrt(floor(cap))
    h-= int(h*h==cap)
    assert h*h<cap<=(h+1)**2
    assert 0<h*min(z for j,n,z in zs)<=h*max(z for j,n,z in zs)<2**228
    C1=C(first*UNIT)
    fee=floor(C1*10**9)+1
    assert fee<2045435572
    gain=2*F(h*B-H0*B0,2**232)
    units=floor(gain*10**12)-1
    assert units>0 and (gain-F(units,10**12))*2**240>4*(K-5)+72
    assert F(36350271,10**9)/1400>F(1,2**16)
    assert L-64>240
    return dict(k=K,J=J,width=L-64,exact_prices=len(zs),first_saving_units=int(first*UNIT),
                first_price_upper=fee,H=h,B=B,log_gain_numerator_over_10_12=units)

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-adaptive-extended-grid-617121041.json"
    print(json.dumps(replay(json.loads(path.read_text())["seed"]),indent=2))
