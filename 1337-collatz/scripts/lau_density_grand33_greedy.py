#!/usr/bin/env python3
"""Greedy integer W1 selection at each degree on §60's H24 period."""
from fractions import Fraction
from inspect import getsource
import json
import sys
import lau_density_grand33_square_tail as square
import lau_density_grand33_phase_round as phase
from lau_density_grand33 import frac_log3_hi, frac_log3_hi_frac, LOG3_2_HI, PI_HI

UNIT = 2**48


def gain(v, m, D):
    q = max(0, 2*m-v-1)
    A = m*m-q*(q+1)//2
    return max(0, A*UNIT-D), m*min(v,m+1)


def greedy(v, a, sav):
    D, s = v*UNIT, v
    offset = int(2*sav)
    assert offset == 2*sav
    offset = (offset-2*(v*(v+1)+1)*a)*UNIT
    best = None
    for T in range(1,3*v+1):
        cap = 3*v//4 if T == 1 else v
        low = (v+1)//2
        assert 2 <= low <= cap
        center = -(-(v*(v+1)*UNIT+2*D)//(2*(v+1)*UNIT))
        chosen = low
        num, den = gain(v, low, D)
        for m in (max(low,min(cap,center)), cap):
            x, y = gain(v,m,D)
            if x*den > num*y:
                chosen, num, den = m,x,y
        D += num//chosen
        s += min(v,chosen+1)
        assert D <= v*(v+1)//2*UNIT and s <= 6*v*v
        z = offset+4*a*D
        if best is None or z*best[0]**2 > best[3]*s*s:
            best = s,T,D,z
    return best[:3]


def better_loss(v, a, sav, fallback):
    s, T, D = greedy(v, a, sav)
    eta = Fraction(v*(v+1),2)-Fraction(D,UNIT)
    logD = (
        Fraction(v*(v+1),2)*(frac_log3_hi(64)+16*v*frac_log3_hi(v))
        + T*(2*v*frac_log3_hi(4*s)+v*v*LOG3_2_HI)
    )
    def raw(s, eta, logD):
        loss = (v*frac_log3_hi(9*s)+(2*eta+1)*a
                +2*s*frac_log3_hi_frac(1+PI_HI*v)+2*logD)
        return Fraction(sav-loss,2*s*s)
    return max(fallback,raw(s,eta,logD))


def certificate(L):
    src = getsource(phase.certificate)
    old = '    new_buckets = seed.B1.replace(old, new)'
    assert src.count(old) == 1
    src = src.replace(old, old+'''
    old = "raw = Fraction(sav-loss,2*s*s)"
    assert new_buckets.count(old) == 1
    new_buckets = new_buckets.replace(old, "raw = better_loss(v,a,sav,Fraction(sav-loss,2*s*s))")
''')
    old = '            patched.__globals__["rounded_24"] = scope["_eval_vmvt_single_d"]'
    assert src.count(old) == 1
    src = src.replace(old, old+'\n            patched.__globals__["better_loss"] = better_loss')
    sq = getsource(square.certificate)
    old = "    L = 4702700000"
    assert sq.count(old) == 1
    sq = sq.replace(old, "    L = selected_L")
    old = '           "getsource": lambda f: g if f is guard.certificate else getsource(f)}'
    assert sq.count(old) == 1
    sq = sq.replace(old, old[:-1]+', "better_loss": better_loss}')
    env = {**vars(square), "getsource": lambda f: src if f is phase.certificate else getsource(f),
           "selected_L": L, "better_loss": better_loss}
    exec(compile(sq,"<H24 greedy integer W1 composition>","exec"),env)
    ans = env["certificate"]()
    ans["seed"]["name"] = "Per-degree greedy integer W1 envelope with weak-L2 selector"
    assert L+2 <= 4702700000 and int(ans["seed"]["k"]) < 2*(3176761022460-1)
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv)>1 else 4700690000
    print(json.dumps(certificate(L), indent=2))
