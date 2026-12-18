#!/usr/bin/env python3
"""Reprice exact pairs with 144-bit ceilings at nominal width 617121040."""
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as base
from lau_density_indexed_overlap_617121160 import F, UNIT


K,J,L=159293816134,496059201,617121040
TOP,LAST=328406899154469361387122012024252753,3516023683692968431266246
H0=142698049956


H_OLD=4086106961667337453836563070566794
B_OLD=7516091859532782608115594942398264299751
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
    scope=dict(vars(base), K=K,J=J,L=L,TOP=TOP,LAST=LAST)
    scope["factor_function"]=FunctionType(base.factor_function.__code__,scope)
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
    assert delta==F(22147585825185729441,2**79)
    r0=F(3**67,4900000000*2**74)
    x=delta*lo
    v=F(ceil(2**160/(r0*sum(x**j/factorial(j) for j in range(25)))),2**160)
    prices=[(n,1+v*price(y,ln_hi)) for y,n in counts]
    zs=[(n,C,floor(2**100/C)) for n,C in prices]
    B=sum(n*z for n,C,z in zs)
    T=sum(n*C*z*z for n,C,z in zs)
    xi=F(3,2)*F(11671,10000)*r0*r0
    K_lo=F(24014716,10**9)/F(8992611,10000)
    cap=(1-v)*2**465/T
    H=isqrt(floor(cap))
    H-=int(H*H==cap)
    residual=1-v-F(H*H,2**465)*T
    assert H*H<cap<=(H+1)**2
    assert 0<H*min(z for _,_,z in zs)<=H*max(z for _,_,z in zs)<2**228
    r=0
    while residual<=F(1,2**r): r+=1
    assert r<150
    beta_units=floor(2**24*K_lo*(xi-F(1,2**32)))
    beta_power=r-48+24
    beta=F(beta_units,2**beta_power)
    assert 0<21*beta<1
    assert 155807448716587076683>r+32
    gain=2*F(H*B-H_OLD*B_OLD,2**232)
    excess=0
    while beta*2**excess<F(1,2**80):excess+=1
    assert 0<gain and (gain/2)*2**240>4*(K-5)+excess
    j=0
    while F(1,2**j)>=gain/2:j+=1
    return dict(H=H,B=B,legal_power=r,beta_units=beta_units,beta_power=beta_power,
                prefactor_loss_at_most_bits=excess,log2_saving_over_M_gt_power=j,
                gain_interval_times_2_to_60=floor(gain*2**60))

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-adaptive-fine-grid-617121040.json"
    print(json.dumps(replay(json.loads(path.read_text())["seed"]),indent=2))
