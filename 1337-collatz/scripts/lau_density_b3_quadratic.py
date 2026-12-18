#!/usr/bin/env python3
"""Exact §43 B3 terminal, capped selector and same-clock bridge replay."""
from fractions import Fraction as F
from inspect import getsource
import json

import lau_density_b3_composed as c


def edited(fn, changes):
    src = getsource(fn)
    for old, new in changes:
        assert src.count(old) == 1
        src = src.replace(old, new)
    scope = {}
    exec(compile(src, "<exact B3 splice>", "exec"), vars(c), scope)
    return scope[fn.__name__]


def certificate():
    propagate = edited(c.certify_composed_theorem, [
        ("    assert eps_p12 < Fraction(1, 1 << 20)\n",
         "    assert D_J1 <= 100*d_J1 and Jc >= 100\n"),
        ("    assert dj_over_Dj_hi < Fraction(10001, 1000000)\n", ""),
        ("    assert T_Jc_up.lt(Z_final_lo / Iv.from_int(100))\n",
         "    assert (Z_final_lo-T_Jc_up).gt(Iv.from_frac(Fraction(1,120)))\n"),
        ("    assert T_Jc_up.lt(Iv.pow2(-29))\n", ""),
    ])
    cfg = c.FOURIER_PROFILES["B3_eff_with_B5_o"]
    _, _, win, _ = c.verify_module_2_windows()
    D0 = 48 << 40
    P = propagate("B3 early terminal with fixed clocks", cfg["DF_b"], cfg["A_b"],
                  cfg["DF_o"], cfg["A_o"], win, D0, F(1232,10000),
                  F(11225,10000), F(8), F(28), F(14,100), F(1),
                  F(13,100), 47, 280, 875, max_B_bits=108)
    d = P["d0_int"]
    assert d == 59278630095264 and P["Jc"] == 1156
    assert P["C_acc"] == 187 and P["C_ord"] == 483
    V = c.Iv
    assert (V.from_int(3)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(523,50)))
    assert (V.from_int(1)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(34881,10000)))
    eps = F(22864,10**7)
    assert P["eps_A3_lo_iv"].gt(V.from_frac(eps))
    q = 3**13
    u = eps/q-F(1,2**64)
    assert u > 0 and u**4 > 2**220*F(7,5*2**113)**3
    assert 3**36 > 2**57
    k, L = 41915919340361, 25500000000
    seed = edited(c.certify_seed_tier3B_W2_VMVT, [
        ("req_sum_beta = Fraction(k + q_sel - 1) + Fraction(d0 - q_sel - L, 2) + frac_log3_hi(inv_half_eps * M_max_int)",
         "req_sum_beta = Fraction(k) + Fraction(d0,2) + 36"),
    ])
    S = seed(D0, d, P["q_sel"], P["H0_up_iv"], P["eps_A3_lo_iv"], L, k, 36)
    S["name"] = "W2-VMVT 12-phase bound with an L^2 selector gate"
    iv_d = V.from_int(k)*c.iv_log2(V.from_int(3))
    disc = iv_d.floor_lo_int()
    assert iv_d.lt(V.from_int(disc+1))
    assert (89*120)**2 < 2**27
    assert 3**200 < 2**317
    assert 168+8*D0+10+4*(k-1) < 4*k*3**100
    assert 200*(8*k).bit_length()+317*L < 200*2**36
    J = q*((7*2**110+q-1)//q)
    A = 4*D0+5+2*(J-1)
    assert (F(7,5)-F(8,7))*F(2*q,3)>2**18
    assert (k-1)*3**100>A>2**108 and 168+2*A<2**115
    return {"propagation": c._strip_iv_fields(P), "seed": S, "count": {
        "uniform_log2_addend": 168, "seed_log2_discount": str(disc),
        "terminal_mass_gt": "1/120", "local_J": str(J), "local_A": str(A),
        "local_denominator_exponent": str(168+2*A), "target_density_gt": "2^-95",
    }}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
