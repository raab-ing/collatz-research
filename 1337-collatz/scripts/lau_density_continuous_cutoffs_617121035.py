#!/usr/bin/env python3
"""Certify the continuous reciprocal optimizer against the indexed nominal 035 row."""
import hashlib
import json
from fractions import Fraction as F
from math import factorial, floor
from pathlib import Path

import lau_density_indexed_reserve1600_617121035 as row
from lau_density_indexed_reserve1600_617121035 import Q,U,width,K,S

def directed_prices(counts,first,delta,ln_hi,v_old):
    lo=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(180))
    hi=lo+F(8,3*361*2**361)
    u=width.indexed.ceil(hi*Q)
    x=delta*lo
    r0=F(3**67,4900000000*2**74)
    v=F(width.indexed.ceil(Q/(r0*sum(x**j/factorial(j) for j in range(25)))),Q)
    assert v<=v_old
    def price_exp(y):
        t=width.indexed.ceil(F(y*u,U))
        assert 0<=t<=7*Q
        term=total=Q
        for j in range(1,194):
            term=-(-term*t//(j*Q))
            total+=term if j<=192 else 2*term
        return F(total,Q)
    def new(y):
        return 1+v*price_exp(y)
    z = [(n, new(y)) for y, n in counts]
    assert sum(n for n,C in z)==K-5
    receipt=row.read("lau-density-indexed-reserve1600-617121035.json")
    assert len(z)==receipt["prices"]
    weights=[(n,C,floor(2**192/C)) for n,C in z]
    B=sum(n*w for n,C,w in weights)
    T=sum(n*C*w*w for n,C,w in weights)
    H=receipt["H1600"]
    a=1-v-F(1,2**1600)
    cap=a*2**649*S*S/T
    assert B==receipt["weighted_sum"] and H*H<cap<=(H+1)**2
    X=F(H*B,2**324*S)
    scale=2**1024
    Vlo=F(sum(n*floor(scale/C) for n,C in z),scale)
    Vhi=Vlo+F(K-5,scale)
    assert 0<Vlo<Vhi
    assert all(2*a*2**1200>=Vhi*C*C and 512*a<Vlo*C*C for n,C in z)
    eps=F(1,2**550)
    assert 2*eps*2**600>4*(K-5)
    for p in range(1,500):
        if 2*a*Vlo>(X+F(1,2**(p+1))+eps)**2:
            break
    else:
        raise AssertionError("no gain below 2^-499")
    return dict(width=receipt["width"],prices=len(z),reserve=1600,
                reciprocal_sum_floor_lattice_numerator=int(Vlo*scale),
                reciprocal_lattice_log2=1024,log_gain_lower_power=p)

if __name__=="__main__":
    p=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121035-neighbor.json"
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="6adb5bab4f0a572cd642ef7ea5e36a5daeef483b2fb06284bf832f507a873788"
    row.directed_prices=directed_prices
    print(json.dumps(row.replay(json.loads(raw)),indent=2))
