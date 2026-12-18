#!/usr/bin/env python3
"""Replay the grand H24 narrow-window profile with the quadratic census and segmented clocks."""
from fractions import Fraction as F
from inspect import getsource
import json

import lau_density_grand33 as c
from lau_density_b3_segmented_clocks import SEGMENTED, ACCELERATED
from lau_density_b3_terminal_clocks import WIDTH
from lau_density_b3_triangle_sum import OLD, NEW


def edited(fn, changes):
    src = getsource(fn)
    for old, new in changes:
        assert src.count(old) == 1
        src = src.replace(old, new)
    scope = {}
    exec(compile(src, "<grand H24 quadratic composition>", "exec"), vars(c), scope)
    return scope[fn.__name__]


def sharper(d, u):
    V = c.Iv
    assert d >= 2**36 and 128 <= u+1 <= d//64
    dv, x = V.from_int(d), V.from_int(u+1)
    g = x.sq() / (V.from_int(4)*dv + V.from_int(2)*x)
    gp = x*(V.from_int(4)*dv+x)/(V.from_int(2)*(V.from_int(2)*dv+x).sq())
    return (V.from_frac(F(5,4))*dv.sqrt()/x*c.iv_exp(-g)*(V.from_int(1)+V.from_int(1)/gp)+V.pow2(-200)).hi_iv()


def certificate():
    propagate = edited(c.certify_composed_theorem, [
        ("    def_tail = iv_exact_tilt_deficit(D_tail, x_tail + 1)\n",
     "    assert D_tail >= 2**36 and 128 <= x_tail + 1 <= D_tail//64\n"
     "    xdef, ddef = Iv.from_int(x_tail+1), Iv.from_int(D_tail)\n"
     "    def_tail = (Iv.from_frac(Fraction(5,4))*ddef.sqrt()/xdef*iv_exp(-xdef.sq()/(Iv.from_int(4)*ddef+Iv.from_int(2)*xdef))).hi_iv()\n"),
        (WIDTH, SEGMENTED),
        (ACCELERATED, "    C_acc_up = C_acc_up0\n"),
        ("    assert eps_p12 < Fraction(1, 1 << 20)\n",
         "    assert D_J1 <= 100*d_J1 and Jc >= 100\n"),
        ("    assert dj_over_Dj_hi < Fraction(10001, 1000000)\n", ""),
        ("    C_acc_int = C_acc_up.ceil_hi_int()",
         "    assert (Z_final_lo-T_Jc_up).gt(Iv.from_frac(Fraction(1,590000)))\n    C_acc_int = C_acc_up.ceil_hi_int()"),
    ])
    # Rounded downward input from the audited §52 Tier 1C window.
    win = dict(q=13, y_star=481580, M0_lo=F(576722,10**9),
               width=F(1,8192), delta0_blk=16544, Delta0_blk=1600)
    D0 = 4300000000000
    cfg = c.FOURIER_PROFILES["H24_A173_eff_with_B6B8_o"]
    old_tail = c.iv_cumdeg_deficit_sum
    c.iv_cumdeg_deficit_sum = sharper
    try:
        P = propagate("H24 Tier 1C with segmented terminal clocks",
                  cfg["DF_b"], cfg["A_b"], cfg["DF_o"], cfg["A_o"], win,
                  D0, F(1232,10000), F(11225,10000), F(9,4), F(15),
                  F(14,100), F(1), F(7,1000), 43, 305, 1020, max_B_bits=110)
    finally:
        c.iv_cumdeg_deficit_sum = old_tail
    d = P["d0_int"]
    V = c.Iv
    assert d == 4829760000000 and P["Jc"] == 1326
    assert P["C_acc"] == 170 and P["C_ord"] == 439
    assert P["eps_A3_lo_iv"].gt(V.from_frac(F(1,120000)))
    assert (V.from_int(3)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(523,50)))
    assert (V.from_int(1)/c.LN43_IV+V.from_frac(F(1,10**8))).lt(V.from_frac(F(34881,10000)))
    assert 120000 < 2**17 and 3**13 < 2**21 and 3**71 > 2**112
    k,L = 3415123296000,4850000000
    seed = edited(c.certify_seed_tier3B_W2_VMVT, [
        (OLD, NEW),
        ("req_sum_beta = Fraction(k + q_sel - 1) + Fraction(d0 - q_sel - L, 2) + frac_log3_hi(inv_half_eps * M_max_int)",
         "req_sum_beta = Fraction(k) + Fraction(d0,2) + 71"),
    ])
    S = seed(D0, d, 13, P["H0_up_iv"], P["eps_A3_lo_iv"], L, k, 33)
    S["name"] = "W2-VMVT triangular bound with the unrestricted weak-L2 selector"
    disk = V.from_int(k)*c.iv_log2(V.from_int(3))
    disc = disk.floor_lo_int()
    assert disk.lt(V.from_int(disc+1))
    assert 2**36 > 210*16512 and 518 < 2**10
    assert (89*590000)**2 < 2**52
    assert 3**200 < 2**317
    assert 193+8*D0+10+4*(k-1) < 4*k*3**100
    assert 200*(8*k).bit_length()+317*L < 200*2**33
    assert disc <= 2*(k-1) and (k-1)*3**100 > 2**110
    return {"propagation":c._strip_iv_fields(P),"seed":S,"count":{
        "uniform_log2_addend":193,"seed_log2_discount":str(disc),"terminal_mass_gt":"1/590000",
    }}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))

