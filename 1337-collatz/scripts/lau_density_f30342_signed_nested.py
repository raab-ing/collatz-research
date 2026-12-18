#!/usr/bin/env python3
"""The finite Pythagorean chain pays for nested offset events only once."""
import argparse
from fractions import Fraction as F
import json
from math import isqrt

import lau_density_grand33_tapered_window as knot
import lau_density_f30342_floor34 as base


def knot_choice(Iv, step, m, Q, DF, Ab, ratios, exps, H, debit, w, h):
    knots=[m]
    for ratio in ratios:
        t=m*ratio.numerator//ratio.denominator
        if knots[-1]<t<Q:
            knots.append(t)
    knots.append(Q)
    scope,data=knot.continuous_data(step,knots,DF,Ab)
    def up(a):
        return F(a.hm)*F(2)**a.he
    rank_rest=sum(up(Iv.from_int(8)*scope["iv_pow_int"](n,-16)) for _,_,_,_,n in data)
    c0,C0=data[0][2:4]
    max_x=min(2*up(n)**2 for _,_,_,_,n in data)
    assert max_x>20
    coef=sum((K*C for K,C,_,_,_ in data),Iv.from_int(0))
    def attempt(x):
        assert F(20)<=x<=max_x
        y=Iv.from_frac(x)+c0
        a2=Iv.from_int(0)
        for K,C,_,_,_ in data:
            h2=Iv.from_int(2)*(C-c0+C*scope["iv_ln"](y/C))+Iv.pow2(-40)
            assert h2.gt(Iv.from_int(0))
            a2+=K*h2
        alpha=(H*a2).sqrt().hi_iv()
        beta=(H*(Iv.from_frac(rank_rest)/Iv.from_int(2)+C0/y)+debit).hi_iv()
        return up(h*alpha.sq()+w*alpha+beta),alpha,beta
    # Keep a checked finite candidate at the grid point before the convex update.
    best=attempt(min(max_x,max(F(20),up(scope["iv_pow_frac"](Iv.from_int(m),F(21,20))))))
    if len(exps)==1:
        return best[1:]
    value=up(best[1])
    for _ in range(8):
        rho=up(h)+up(w)/(2*value)
        proposed=(C0/(Iv.from_int(2)*Iv.from_frac(rho)*coef))-c0
        trial=attempt(min(max_x,max(F(20),up(proposed))))
        if trial[0]<best[0]:
            best=trial
        nxt=up(trial[1])
        if abs(nxt-value)*2**40 <= value:
            break
        value=nxt
    return best[1:]


def run(width, period, propagation_only=False):
    old=knot.knot_choice
    knot.knot_choice=knot_choice
    try:
        return base.run(width,period,F(1),propagation_only)
    finally:
        knot.knot_choice=old


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("width",type=int)
    cli.add_argument("period",type=int)
    cli.add_argument("--propagation",action="store_true")
    a=cli.parse_args()
    print(json.dumps(run(a.width,a.period,a.propagation),indent=2))
