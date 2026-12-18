#!/usr/bin/env python3
"""Exact smaller B3 initialization, terminal and same-clock bridge replay."""
from fractions import Fraction as F
from inspect import getsource
import json

import lau_density_b3_composed as c
from lau_density_b3_terminal_clocks import WIDTH
from lau_density_b3_segmented_clocks import SEGMENTED, ACCELERATED, RECEIPT_LINE


def edited(fn, changes):
    src = getsource(fn)
    for old, new in changes:
        assert src.count(old) == 1
        src = src.replace(old, new)
    scope = {}
    exec(compile(src, "<exact B3 splice>", "exec"), vars(c), scope)
    return scope[fn.__name__]


def sharper(d, u):
    V = c.Iv
    assert d >= 2**36 and 128 <= u+1 <= d//64
    dv = V.from_int(d)
    x = V.from_int(u+1)
    g = x.sq() / (V.from_int(4)*dv + V.from_int(2)*x)
    gp = x*(V.from_int(4)*dv+x)/(V.from_int(2)*(V.from_int(2)*dv+x).sq())
    return (V.from_frac(F(5,4))*dv.sqrt()/x*c.iv_exp(-g)*(V.from_int(1)+V.from_int(1)/gp)+V.pow2(-200)).hi_iv()


def certificate():
    propagate = edited(c.certify_composed_theorem, [
        (WIDTH, SEGMENTED),
        (ACCELERATED, "    C_acc_up = C_acc_up0\n"),
        (RECEIPT_LINE, RECEIPT_LINE + '        "segment_clock_acc_upper": [fmt_iv_hi(a, 6) for a in widths],\n'),
        ("    c_half = (c_cur / Iv.from_int(2)).lo_iv()\n    c_half_10 = (c_half / Iv.from_int(10)).lo_iv()\n    assert d_prev.le_iv(c_half_10)\n    delta_J1_ub = (Iv.from_frac(Fraction(3, 5)) * alpha_J1_base + beta_J1_base / c_half).hi_iv()\n    assert delta_J1_ub.le_iv(c_half_10)\n    assert (Iv.from_frac(Fraction(18, 25)) * alpha_J1_base).le_iv(c_half_10)\n    assert (Iv.from_int(2) * beta_J1_base).le_iv(c_half.sq())\n    total_tail_drop = (Iv.from_frac(Fraction(3, 5)) * alpha_tail_sum + beta_tail_sum / c_half).hi_iv()\n    c_final = (c_cur - total_tail_drop).lo_iv()\n    assert c_final.ge_iv(c_half)\n    Z_final_lo = c_final.sq().lo_iv()\n    assert Z_final_lo.gt(Iv.pow2(-20))\n\n", "    # Square-mass budget: monotone lower surrogate, no fixed fraction floor.\n    eta = (c_cur / Iv.from_int(30)).lo_iv()\n    assert d_prev.le_iv(eta), \"incoming decrement exceeds cap\"\n    H = (c_cur + eta).hi_iv()\n    Z_final_lo = (c_cur.sq() - H * alpha_tail_sum - beta_tail_sum).lo_iv()\n    assert Z_final_lo.gt(Iv.pow2(-20)), \"square-mass budget too small\"\n    c_final = Z_final_lo.sqrt().lo_iv()\n    assert (H * alpha_J1_base + beta_J1_base).le_iv(Iv.from_int(2) * eta * c_final), \"one-step tail budget exceeds cap\"\n\n"),
        ("    assert eps_p12 < Fraction(1, 1 << 20)\n",
         "    assert D_J1 <= 100*d_J1 and Jc >= 100\n"),
        ("    assert dj_over_Dj_hi < Fraction(10001, 1000000)\n", ""),
        ("    assert T_Jc_up.lt(Z_final_lo / Iv.from_int(100))\n",
         "    assert (Z_final_lo-T_Jc_up).gt(Iv.from_frac(Fraction(1,5500)))\n"),
        ("    assert T_Jc_up.lt(Iv.pow2(-29))\n", ""),
    ])
    cfg = c.FOURIER_PROFILES["B3_eff_with_B5_o"]
    _, _, win, _ = c.verify_module_2_windows()
    D0 = 38 << 40
    original = c.iv_cumdeg_deficit_sum
    c.iv_cumdeg_deficit_sum = sharper
    try:
        P = propagate("B3 smaller depth with terminal-onset width", cfg["DF_b"], cfg["A_b"],
                  cfg["DF_o"], cfg["A_o"], win, D0, F(1232,10000),
                  F(11225,10000), F(7), F(17), F(14,100), F(1),
                  F(13,100), 47, 280, 960, max_B_bits=109)
    finally:
        c.iv_cumdeg_deficit_sum = original
    d = P["d0_int"]
    assert d == 46928915492084 and P["Jc"] == 1241
    assert P["C_acc"] == 170 and P["C_ord"] == 439
    V = c.Iv
    assert (V.from_int(3)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(523,50)))
    assert (V.from_int(1)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(34881,10000)))
    eps = F(1,500)
    assert P["eps_A3_lo_iv"].gt(V.from_frac(eps))
    q = 3**13
    u = eps/q-F(1,2**64)
    assert u > 0 and u**4 > 2**220*F(1,2**113)**3
    assert 3**36 > 2**57
    assert 2**36 > 210*16512 and 518 < 2**10
    k, L = 33183436144452, 21880000000
    seed = edited(c.certify_seed_tier3B_W2_VMVT, [
        ("req_sum_beta = Fraction(k + q_sel - 1) + Fraction(d0 - q_sel - L, 2) + frac_log3_hi(inv_half_eps * M_max_int)",
         "req_sum_beta = Fraction(k) + Fraction(d0,2) + 36"),
    ])
    S = seed(D0, d, P["q_sel"], P["H0_up_iv"], P["eps_A3_lo_iv"], L, k, 36)
    S["name"] = "W2-VMVT 12-phase bound with an L^2 selector gate"
    iv_d = V.from_int(k)*c.iv_log2(V.from_int(3))
    disc = iv_d.floor_lo_int()
    assert iv_d.lt(V.from_int(disc+1))
    assert (89*5500)**2 < 2**39
    assert 3**200 < 2**317
    assert 180+8*D0+10+4*(k-1) < 4*k*3**100
    assert 200*(8*k).bit_length()+317*L < 200*2**36
    assert k < 34929932783634-1 and L+2 <= 22650000000
    assert disc <= 2*(k-1) and (k-1)*3**100 > 2**109
    assert F(161,256)*3 < 2 and D0 > 1024
    return {"propagation": c._strip_iv_fields(P), "seed": S, "count": {
        "uniform_log2_addend": 180, "seed_log2_discount": str(disc),
        "terminal_mass_gt": "1/5500",
    }}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
