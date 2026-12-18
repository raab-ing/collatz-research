#!/usr/bin/env python3
"""Exact B3 starting-block tail, selector reserve and shorter bridge replay."""
from fractions import Fraction as F
from inspect import getsource
import json

import lau_density_b3_square_mass as base
from lau_density_b3_triangle_sum import OLD, NEW

c = base.c


def starting_tail(d, x):
    V = c.Iv
    assert d >= 2**36 and 128 <= x <= d//64
    dv, xv = V.from_int(d), V.from_int(x)
    g = xv.sq() / (V.from_int(4)*dv + V.from_int(2)*xv)
    return (V.from_frac(F(5,4))*dv.sqrt()/xv*c.iv_exp(-g)).hi_iv()


def certificate():
    def edited(fn, changes):
        if fn is c.certify_seed_tier3B_W2_VMVT:
            changes = [*changes, (OLD, NEW)]
        return base.edited(fn, changes)

    src = getsource(base.certificate)
    for old, new in [
        ("38 << 40", "147 << 38"),
        ("F(7), F(17)", "F(5), F(17)"),
        ("960, max_B_bits", "960, reserve_A3_frac=F(1,100), max_B_bits"),
        ("46928915492084", "45385201166686"),
        ("33183436144452, 21880000000", "32091875744963, 21240000000"),
        ("L+2 <= 22650000000", "L+2 <= 21678000000"),
        ("k < 34929932783634-1", "k < 33183436144452-1"),
        ("eps = F(1,500)", "eps = F(1,1000)"),
        ("u**4 > 2**220*F(1,2**113)**3", "u**4 * 3**216 > 2**220"),
        ("5500", "800000"),
        ("(89*800000)**2 < 2**39", "(89*800000)**2 < 2**53"),
        ("180+8*D0+10", "194+8*D0+10"),
        ('"uniform_log2_addend": 180', '"uniform_log2_addend": 194'),
        ("L, k, 36)", "L, k, 35)"),
        ("317*L < 200*2**36", "317*L < 200*2**35"),
    ]:
        assert src.count(old) == (3 if old == "5500" else 1)
        src = src.replace(old, new)
    scope = {**vars(base), "edited": edited}
    exec(compile(src, "<B3 starting block>", "exec"), scope)
    original = c.iv_exact_tilt_deficit
    c.iv_exact_tilt_deficit = starting_tail
    try:
        return scope["certificate"]()
    finally:
        c.iv_exact_tilt_deficit = original


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
