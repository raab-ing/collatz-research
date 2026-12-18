#!/usr/bin/env python3
"""Replay indexed pair prices at the pinned nominal 617121041 row."""
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as base
from lau_density_indexed_overlap_617121160 import F, BINS, ROUND

K,J,L=159287782976,496059202,617121041
TOP,LAST=328399605512849360898355807992194545,3516023679286227945098438
HO=143906358093

def replay(seed):
    scope=dict(vars(base), K=K,J=J,L=L,TOP=TOP,LAST=LAST)
    scope["factor_function"]=FunctionType(base.factor_function.__code__,scope)
    counts,first=FunctionType(base.reconstruct.__code__,scope)(seed)
    delta=F(seed["tail_charged_gate_floor"])
    assert delta==F(75502694538608716809,2**80)
    x=delta*2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(24))
    v=1/(F(3**67,4900000000*2**74)*sum(x**j/factorial(j) for j in range(17)))
    p=F(1001073440,10**9)
    assert p**BINS>3
    a=[ROUND]
    fbin=-floor(-first*BINS)
    for _ in range(max(counts[-1][0],fbin)):
        a.append(-floor(-a[-1]*p))
    C=lambda j: 1+v*F(a[j],ROUND)
    Z=2**100
    zs=[(j,n,floor(Z/C(j))) for j,n in counts]
    B=sum(n*z for j,n,z in zs)
    T=sum(n*C(j)*z*z for j,n,z in zs)
    cap=(1-v-F(512,2**48))*2**465/T
    h=isqrt(floor(cap))
    h-= int(h*h==cap)
    assert h*h<cap<=(h+1)**2
    assert 0<h*min(z for j,n,z in zs)<=h*max(z for j,n,z in zs)<2**228
    assert C(fbin)<26
    gain=2*(F(h*B,2**232)-F((K-5)*HO,2**64))
    units=floor(gain)-1
    assert units>0 and (gain-units)*2**240>4*(K-5)
    assert L-64>240
    return dict(k=K,J=J,width=L-64,price_bins=len(zs),first_bin=fbin,
                first_price_upper=floor(C(fbin)*10**9)+1,
                H=h,B=B,log_gain_over_M_gt=units,bins_and_weights=zs)

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-adaptive-extended-grid-617121041.json"
    print(json.dumps(replay(json.loads(path.read_text())["seed"]),indent=2))
