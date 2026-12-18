#!/usr/bin/env python3
"""Replay the scalar reserve/seed balance using the pinned §542 reciprocal bracket."""
import hashlib
import json
from fractions import Fraction as F
from math import ceil, factorial, floor
from pathlib import Path

def run(data):
    Q=2**320
    delta=F(5759883295548084033,2**79)
    lo=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(180))
    x=delta*lo
    r0=F(3**67,4900000000*2**74)
    v=F(ceil(Q/(r0*sum(x**j/factorial(j) for j in range(25)))),Q)
    a=1-v
    ell=617120971
    m=159292288111-5
    R=155805952874140838084
    Vlo=F(data["reciprocal_sum_floor_lattice_numerator"],2**1024)
    Vhi=Vlo+F(m,2**1024)
    assert F(25,16)*2**42*a < 2*Vlo and 2*Vhi < 2**44*a
    assert F(1,2**10)<a<1 and a-F(1,2**1600)>a/4
    assert 512*a<Vlo
    # All old prices are in [1,2^12): the rounded Taylor recurrence has
    # unit-rounding error per term and its argument is <=7. The directed
    # prices are also unchanged, so compare with the verified §542 cap.
    assert 2*(a-F(1,2**1600))*2**1200>Vhi*2**24
    def lim(b):
        s=sum(F(2,(2*j+1)*b**(2*j+1)) for j in range(64))
        return s,s+F(2*b*b,129*b**129*(b*b-1))
    l2,u2=lim(3); l32,u32=lim(5)
    fL=floor(1+ell*(1+l32/u2))
    fU=floor(1+ell*(1+u32/l2))
    assert fL==fU==978113598
    r=fL+23
    assert 1610<=r<R+48-128 and r<2**30
    assert 2**(1800-1580)>4*m+r-1600
    return dict(width=ell,log2_M_floor=fL,reserve_exponent=r,
                continuous_minimizer_bracket=[fL+21,r],
                integer_log_excess_at_most=2*m+2,log_gain_lower_power=1580)

if __name__=="__main__":
    p=Path(__file__).resolve().parents[1]/"results"/"lau-density-continuous-cutoffs-617121035.json"
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="710ebd59be197f43ba0918e3fa6661dc6ee132d74a97f41626dd2db80ee4d478"
    print(json.dumps(run(json.loads(raw)),indent=2))
