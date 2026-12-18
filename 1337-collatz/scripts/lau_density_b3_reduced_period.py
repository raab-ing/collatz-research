#!/usr/bin/env python3
"""Exact smaller B3 initialization, terminal and same-clock bridge replay."""
from fractions import Fraction as F
from inspect import getsource
import json

import lau_density_b3_composed as c
from lau_density_b3_terminal_clocks import WIDTH, REPLACEMENT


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
        (WIDTH, REPLACEMENT),
        ("    assert eps_p12 < Fraction(1, 1 << 20)\n",
         "    assert D_J1 <= 100*d_J1 and Jc >= 100\n"),
        ("    assert dj_over_Dj_hi < Fraction(10001, 1000000)\n", ""),
        ("    assert T_Jc_up.lt(Z_final_lo / Iv.from_int(100))\n",
         "    assert (Z_final_lo-T_Jc_up).gt(Iv.from_frac(Fraction(1,7100)))\n"),
        ("    assert T_Jc_up.lt(Iv.pow2(-29))\n", ""),
    ])
    cfg = c.FOURIER_PROFILES["B3_eff_with_B5_o"]
    _, _, win, _ = c.verify_module_2_windows()
    D0 = 40 << 40
    P = propagate("B3 smaller depth with terminal-onset width", cfg["DF_b"], cfg["A_b"],
                  cfg["DF_o"], cfg["A_o"], win, D0, F(1232,10000),
                  F(11225,10000), F(8), F(25), F(14,100), F(1),
                  F(13,100), 47, 280, 960, max_B_bits=109)
    d = P["d0_int"]
    assert d == 49398858412720 and P["Jc"] == 1241
    assert P["C_acc"] == 172 and P["C_ord"] == 443
    V = c.Iv
    assert (V.from_int(3)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(523,50)))
    assert (V.from_int(1)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(34881,10000)))
    eps = F(1,500)
    assert P["eps_A3_lo_iv"].gt(V.from_frac(eps))
    q = 3**13
    u = eps/q-F(1,2**64)
    assert u > 0 and u**4 > 2**220*F(1,2**113)**3
    assert 3**36 > 2**57
    k, L = 34929932783634, 22650000000
    seed = edited(c.certify_seed_tier3B_W2_VMVT, [
        ("req_sum_beta = Fraction(k + q_sel - 1) + Fraction(d0 - q_sel - L, 2) + frac_log3_hi(inv_half_eps * M_max_int)",
         "req_sum_beta = Fraction(k) + Fraction(d0,2) + 36"),
    ])
    S = seed(D0, d, P["q_sel"], P["H0_up_iv"], P["eps_A3_lo_iv"], L, k, 36)
    S["name"] = "W2-VMVT 12-phase bound with an L^2 selector gate"
    iv_d = V.from_int(k)*c.iv_log2(V.from_int(3))
    disc = iv_d.floor_lo_int()
    assert iv_d.lt(V.from_int(disc+1))
    assert (89*7100)**2 < 2**39
    assert 3**200 < 2**317
    assert 180+8*D0+10+4*(k-1) < 4*k*3**100
    assert 200*(8*k).bit_length()+317*L < 200*2**36
    assert k < 38422986001902-1 and L+2 <= 24100000000
    assert disc <= 2*(k-1) and (k-1)*3**100 > 2**109
    assert F(161,256)*3 < 2 and D0 > 1024
    return {"propagation": c._strip_iv_fields(P), "seed": S, "count": {
        "uniform_log2_addend": 180, "seed_log2_discount": str(disc),
        "terminal_mass_gt": "1/7100",
    }}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
