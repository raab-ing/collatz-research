#!/usr/bin/env python3
"""Replay exact argument pair prices at the pinned nominal 617121040 row."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as base
from lau_density_indexed_overlap_617121160 import F, UNIT
from lau_density_exact_pair_price import price_exponential

K,J,L=159293816134,496059201,617121040
TOP,LAST=328406899154469361387122012024252753,3516023683692968431266246
H0=142698049956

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
    assert delta==F(22147585825185729441,2**79)
    x=delta*2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(24))
    v=1/(F(3**67,4900000000*2**74)*sum(x**j/factorial(j) for j in range(17)))
    C=lambda y: 1+v*price_exponential(y)
    Z=2**100
    zs=[(j,n,floor(Z/C(j))) for j,n in counts]
    B=sum(n*z for j,n,z in zs)
    T=sum(n*C(j)*z*z for j,n,z in zs)
    roots=[]
    for reserve,fee_bits in [(F(512,2**48),0),(F(1,2**112),80)]:
        cap=(1-v-reserve)*2**465/T
        h=isqrt(floor(cap))
        h-=int(h*h==cap)
        assert h*h<cap<=(h+1)**2
        assert 0<h*min(z for j,n,z in zs)<=h*max(z for j,n,z in zs)<2**228
        gain=2*(F(h*B,2**232)-F((K-5)*H0,2**64))
        units=floor(gain)-1
        assert units>0 and (gain-units)*2**240>4*(K-5)+fee_bits
        roots.append(dict(H=h,legal_floor=str(reserve),log_gain_over_M_gt=units))
    assert L-64>240
    beta=F(24014716,10**9)
    assert beta/900>F(1,2**16) and beta<1
    fee=floor(C(first*UNIT)*10**9)+1
    assert 10**9<fee<3*10**9
    return dict(k=K,J=J,width=L-64,exact_prices=len(zs),B=B,first_price_upper=fee,roots=roots)

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-adaptive-fine-grid-617121040.json"
    print(json.dumps(replay(json.loads(path.read_text())["seed"]),indent=2))
