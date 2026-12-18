#!/usr/bin/env python3
"""Audit the first-factor floor and the fixed-four selector obstruction."""
import json
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from types import FunctionType

import lau_density_indexed_overlap_617121160 as old

K, J, L = 159156723264, 496011028, 617121090
LAST = 3516023939627119064549304
UNIT = 2**80


def certificate(seed):
    assert int(seed["k"])==K and seed["projection"]==J
    assert F(seed["actual_top_debit"])*UNIT==LAST
    r=(L-60)*125//237+1
    grid=sorted({r,*seed["depth_grid"]})
    scope=dict(vars(old),K=K,J=J,L=L,LAST=LAST)
    seg=FunctionType(old.factor_function.__code__,scope)(grid,r)
    x=225708125940+K
    lower=min(200*(L-64),225708125940//5)
    y1=F(max(min(seg(d,b) for b in range(lower//d,(x-1)//d+1))
             for d in grid if d>=J),UNIT)
    assert y1>F(1,16)
    delta=F(seed["tail_charged_gate_floor"])
    assert delta<F(43,200)
    x=F(43,200)*F(11,10)
    p=sum(x**j/factorial(j) for j in range(17))
    tail=(x**17/factorial(17))/(1-x/18)
    r0=F(3**67,4900000000*2**74)
    assert r0*(p+tail)<F(50,39)
    assert 3*39**4>50**4
    # Even the relaxed threshold (39/50)^2*sqrt(3) exceeds 21/20.
    assert 3*39**4*20**2>50**4*21**2
    return dict(first_factor=str(y1),fixed4_min_lost_saving=">1/4",
                exact_common_discrepancy_at_q_floor=">39/50",
                required_selector_mass_gain_relaxed=">21/20")


if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121090.json"
    print(json.dumps(certificate(json.loads(path.read_text())["seed"]),indent=2))
