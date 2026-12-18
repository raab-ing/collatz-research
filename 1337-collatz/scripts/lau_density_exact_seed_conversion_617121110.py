#!/usr/bin/env python3
"""Directed seed power and prefix budget, holding the §455 indexed height."""
import json
from fractions import Fraction as F
from math import factorial, floor
from pathlib import Path

Q, LOG_FLOOR, R = 98209878585037542332, 155658974757662226709, 155658974916804228673
K, WIDTH = 159142002014, 617121046
RES = Path(__file__).resolve().parents[1] / "results"


def log_bounds(z):
    n = 90
    p = 2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return p,p+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def certificate(receipt):
    assert Q == (K-2)*WIDTH-K-206 and R==K-2-48+LOG_FLOOR and R>100
    l2,u2=log_bounds(F(1,3))
    l3,u3=log_bounds(F(1,2))
    Y=Q*l3-LOG_FLOOR*u2
    assert 0<Y<Q*u3-LOG_FLOOR*l2<l2
    p=F(floor(2**60*sum(Y**i/factorial(i) for i in range(33))),2**60)
    assert p > F(17447,10000)
    r0=F(3**67,4900000000*2**74)
    xi=F(3,2)*p*r0*r0
    s,old_f=map(F,receipt["rows"][0][3:5])
    f=F(floor(2**50*(old_f+s*xi)/2),2**50)
    assert old_f<f<s*xi 
    price=F(17,8)
    rows=[]
    for req in [f,f/2]:
        q=((s-(req+F(1,2**100))/xi)/(2**48*price)-F(3,2**145))*2**80
        z=floor(q)
        if z==q:
            z-=1
        assert z<q<=z+1 and 0<z<2**76
        assert xi*(s-2**48*price*(F(z,2**80)+F(3,2**145)))>req+F(1,2**100)
        rows.append(z)
    assert all(z>old[0] for z,old in zip(rows,receipt["widths"]))
    scalar=85*sum(F(1,32**j) for j in range(32))*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    uniform=floor(f*scalar*(1+F(2663507662498,10**15))*10**15)
    assert uniform>15323945877 and 21*f*scalar<2
    return dict(power_floor=str(p),seed=str(f),denominator_ratio=str(old_f/f),
                w80=rows,uniform_mul_10_15=uniform)


if __name__ == "__main__":
    r=json.loads((RES/"lau-density-indexed-prefix-617121110.json").read_text())
    print(json.dumps(certificate(r),indent=2))
