#!/usr/bin/env python3
"""Exact B5-R2 bootstrap replay at the full-support 2^78 bridge period."""
import json
from inspect import getsource
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from fractions import Fraction as F

import lau_density_l2_coupling as a6


def lower_head_floor():
    # Checked §19 inequalities; keep the shared §13 certificate unchanged.
    src = getsource(a6.iv_lemma46_layercake)
    old = "    assert n_iv.ge_iv(Iv.pow2(80))"
    spot = "    denom_rn = N_lo - q_up"
    assert src.count(old) == src.count(spot) == 1
    src = src.replace("valid for n >= 2^80", "valid for n >= 2^74")
    src = src.replace(old, "    assert n_iv.ge_iv(Iv.pow2(74))")
    src = src.replace(spot,
        "    assert (Iv.from_int(100) * h_up + Iv.from_int(51) * q_up"
        " + Iv.from_int(251)).le_iv(N_lo)\n" + spot)
    namespace = {}
    exec(compile(src, "<section 19 local head>", "exec"), vars(a6), namespace)
    return namespace["iv_lemma46_layercake"]


def certificate():
    mass, _ = a6.verify_q8_window_fix2()
    def0 = a6.iv_fixed_len_deficit(16544, 1600)
    ln_df = a6.IV_LN_DF_B
    a6.IV_LN_DF_B = a6.iv_ln(a6.Iv.from_int(102405306002))
    original_head = a6.iv_lemma46_layercake
    a6.iv_lemma46_layercake = lower_head_floor()
    try:
        tail = a6.compute_phase3_closed_ret_constant()
        row = a6.verify_full_track(
            "B5-R2 at the d=2^78 bridge period", 79,
            15*(1 << 74), F(1, 15), F(28, 25), mass,
            4412, "(19/32, 20/32]", F(1, 32), F(2, 5),
            F(85, 100), F(85, 100), F(14, 100), 200, def0, tail,
        )
    finally:
        a6.iv_lemma46_layercake = original_head
        a6.IV_LN_DF_B = ln_df
    d = int(row["d0"])
    k, L = d, 5*(1 << 54)
    assert d == 1 << 78
    assert int(row["fix5_section_8_and_downstream"]["prop_7_4_B_Jc_bit_length"]) < 761
    assert F(row["fix6_phase3_tail"]["Z_final_lo"]) - F(1, 2**29) - F(1, 2**32) > F(1, 2**4)
    assert 6396*L**3*(k-1) > 10**7*(d+2)*(d+k+1)*(d+k+2)
    assert L+1 < 9*(1 << 56) and k < 1 << 82  # Compare with §19–20.
    assert 3**20 < 2**35 and (1 << 105)//2 - 2 > 60000  # §20 census boundary.
    assert 3*k < 1 << 80 and L >= 16 and 2**16 > 8*16 + 340
    assert 3**200 < 2**317
    assert 200*(8*k).bit_length()+317*L < 200*2**58
    # Replay the exact all-conductor check; retain its rational coefficient.
    p = Path(a6.__file__).with_name("lau_density_vmvt_seed.py")
    src = p.read_text()
    old = '"C_cert": float(C_cert),'
    assert src.count(old) == 1
    env = {"__name__": "bridge_replay"}
    exec(compile(src.replace(old, '"C_cert": C_cert,'), str(p), "exec"), env)
    constants = env["prove_constants"]()
    with redirect_stdout(StringIO()):
        env["verify_vmvt_algebra_and_barriers"](constants)
    bridge = env["verify_w2_theorem"]("b5_r2_period_78_bridge", d, L, k, 58, constants)
    assert bridge["C_cert"] > F(6396, 10**7)
    assert (1 << 58) - L > (8*k).bit_length()
    return {
        "bootstrap_D_F": 102405306002,
        "bootstrap_A": "17/10",
        "terminal_fourier": "original Lau",
        "propagation": row,
        "bridge": {
            "d": str(d), "L": str(L), "k": str(k),
            "d_lo_crit": bridge["d_lo_crit"],
            "d_hi_crit": bridge["d_hi_crit"],
            "sub_count": bridge["sub_count"],
            "coefficient_gt": "6396/10000000",
            "tower_ceiling": 58,
            "census_log2_denominator_addend": 186,
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
