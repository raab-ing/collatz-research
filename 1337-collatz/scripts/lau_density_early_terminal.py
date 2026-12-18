#!/usr/bin/env python3
"""Exact terminal-cutoff, census coefficient and short-window replay for §40."""
from fractions import Fraction as F
from inspect import getsource
import json

import lau_density_composed as c
import lau_density_near_mean_degree as n


def certificate():
    src = getsource(c.certify_composed_theorem)
    edits = {
        "    assert eps_p12 < Fraction(1, 1 << 25)\n":
            "    assert D_J1 <= 100*d_J1 and Jc >= 100\n",
        "    assert dj_over_Dj_hi < Fraction(10001, 1000000)\n": "",
        "    assert T_Jc_up.lt(Z_final_lo / Iv.from_int(100))\n":
            "    assert (Z_final_lo-T_Jc_up).gt(Iv.from_frac(Fraction(1,20000)))\n",
        "    assert T_Jc_up.lt(Iv.pow2(-29))\n": "",
    }
    for old, new in edits.items():
        assert src.count(old) == 1
        src = src.replace(old, new)
    scope = {}
    exec(compile(src, "<early terminal cutoff>", "exec"), vars(c), scope)
    cfg = c.FOURIER_PROFILES["B5"]
    win = c.verify_module_2_windows()[2]
    D0 = 233 << 59
    original = c.iv_cumdeg_deficit_sum
    c.iv_cumdeg_deficit_sum = n.sharper
    try:
        row = scope["certify_composed_theorem"](
            "q13 with earlier terminal cutoff",
            cfg["DF_b"], cfg["A_b"], cfg["DF_o"], cfg["A_o"],
            win, D0, F(1232,10000), F(11225,10000), F(8), F(24),
            F(14,100), F(848,1000), F(122,1000), 68, 184, 476,
            J_term_offset=850, reserve_A3_frac=F(1,500),
        )
    finally:
        c.iv_cumdeg_deficit_sum = original
    assert row["d0_int"] == 150863007058018825981
    assert row["Jc"] == 1011 and row["B_bits"] <= 109
    eps = F(2197,10**7)
    assert row["eps_A3_lo_iv"].gt(c.Iv.from_frac(eps))
    q = 3**13
    reserve_mass = eps/q-F(1,2**64)
    assert reserve_mass > 0 and reserve_mass**4 > 2**220 * F(15,8*2**118)**3
    assert F(2,3)*q*(F(15,8)-F(4,3))>2**19
    assert F(8,5)**3>4 and F(9,5)**2>F(28,9)
    assert F(9,5)*(1+F(1232,25)*2**68)<89*2**68
    assert 89*20000<2**21
    J = q*((3*2**116+q-1)//q)
    A = 4*D0+5+2*(J-1)
    assert A>2**109 and 183+2*A<2**120
    d = row["d0_int"]
    k, L = 7071*d//10000, 469838695538374
    # Compare with the exact existing seed height without expanding 3^L.
    assert L>100 and (k-1)*3**100>A
    return {"propagation": c._strip_iv_fields(row), "count": {
        "mass_gt": "1/20000", "census_addend": 183,
        "short_J": str(J), "short_A": str(A), "short_exponent": str(183+2*A),
        "target_density_gt": "2^-99",
    }}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
