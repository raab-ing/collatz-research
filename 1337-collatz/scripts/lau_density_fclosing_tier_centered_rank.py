#!/usr/bin/env python3
"""Replay the thirteen-link, centered-rank finite Fourier comparison."""
import argparse
import json

import lau_density_f30342_floor34 as base
import lau_density_fclosing_tier_equal_knots as equal


def run(width, period, propagation_only=False):
    original = base.patched

    def patched(fn, pairs):
        out = []
        for old, new in pairs:
            if "Iv.from_int(30202)" in new:
                new += """
    sigma = Iv.from_int(m_int+1) - N_up/Iv.from_int(2)
    rad = (h_up+Iv.from_int(23))/sigma
    assert rad.lt(Iv.from_frac(Fraction(1,10)))
    for scale, aa in ((DF_int,A_frac),(61620,Fraction(789,500)),(30202,Fraction(153,100)),(32716,Fraction(77,50)),(34066,Fraction(309,200)),(35498,Fraction(31,20)),(38622,Fraction(39,25)),(42146,Fraction(157,100)),(46040,Fraction(79,50)),(50460,Fraction(159,100)),(55488,Fraction(8,5))):
        cen = iv_pow_frac(Iv.from_int(scale)/sigma,aa)
        mul = Iv.from_int(1)+Iv.from_frac(aa*(2*aa+1))*rad.sq()*iv_pow_frac(Iv.from_int(1)-rad,-2*aa-2)
        cen = cen*mul.sqrt()
        if cen.hi_iv().le_iv(Lam.hi_iv()): Lam = cen"""
            out.append((old,new))
        return original(fn,out)

    base.patched = patched
    try:
        return equal.run(width,period,13,propagation_only)
    finally:
        base.patched = original


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("width",type=int)
    p.add_argument("period",type=int)
    p.add_argument("--propagation",action="store_true")
    a = p.parse_args()
    print(json.dumps(run(a.width,a.period,a.propagation),indent=2))
