#!/usr/bin/env python3
"""Exact B5-R2 bootstrap replay at the positive-measure 777*2^58 bridge period."""
import json
from inspect import getsource
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from fractions import Fraction as F

import lau_density_l2_coupling as a6


def lower_head_floor():
    # §23 short exposure and residual bound; leave shared §13 code unchanged.
    src = getsource(a6.iv_lemma46_layercake)
    old = "    assert n_iv.ge_iv(Iv.pow2(80))"
    spot = "    denom_rn = N_lo - q_up"
    assert src.count(old) == src.count(spot) == 1
    src = src.replace("valid for n >= 2^80", "valid for n >= 2^64")
    src = src.replace(old, "    assert n_iv.ge_iv(Iv.pow2(64))")
    src = src.replace("Iv.from_int(2048) * logn_iv","Iv.from_int(64) * logn_iv")
    src = src.replace("Fraction(-502, 10)","Fraction(-6, 10)")
    src = src.replace("Fraction(1, 10 ** 100)","Fraction(1, 10 ** 6)")
    src = src.replace(spot,
        "    assert (Iv.from_int(100) * h_up + Iv.from_int(51) * q_up"
        " + Iv.from_int(251)).le_iv(N_lo)\n" + spot)
    layer = "    head_up = (Iv.from_int(2) * E_trunc_up + Iv.from_int(2)).sqrt()"
    assert src.count(layer)==1
    goldie = """    c = Iv.from_frac(Fraction(1941,1000))
    b = Iv.from_frac(Fraction(3,2))
    E_trunc_up = c-b+c*(Iv.from_frac(X_exp_frac)*logn_iv+b/X_iv-iv_ln(c))
"""
    src = src.replace(layer,goldie+layer)
    namespace = {}
    exec(compile(src, "<section 23 short local head>", "exec"), vars(a6), namespace)
    return namespace["iv_lemma46_layercake"]


def certificate():
    grid = getsource(a6.verify_q8_window_fix2)
    assert grid.count("8, 4412, 160)") == 2 and grid.count("W_4412 = Fraction(1, 32)") == 1
    grid = grid.replace("8, 4412, 160)", "8, 4412, 161)").replace("W_4412 = Fraction(1, 32)", "W_4412 = Fraction(9, 256)")
    v = {}
    exec(compile(grid, "<wider window>", "exec"), vars(a6), v)
    mass, _ = v["verify_q8_window_fix2"]()
    def0 = a6.iv_fixed_len_deficit(16544, 1600)
    ln_df = a6.IV_LN_DF_B
    a6.IV_LN_DF_B = a6.iv_ln(a6.Iv.from_int(102405306002))
    first_n = (21*(1 << 60))*10542//10000
    n = a6.Iv.from_int(first_n)
    q128 = a6.Iv.from_int(128)*a6.iv_ln(n) + a6.Iv.from_int(1)
    h = (a6.Iv.from_int(128)*n*a6.iv_ln(n)).sqrt() + a6.Iv.from_int(1)
    maj = q128*(q128+a6.Iv.from_int(2)*h+a6.Iv.from_int(4))/(a6.Iv.from_frac(F(3, 2))*n-a6.Iv.from_int(1)-q128)
    assert a6.iv_exp(maj).gt(a6.Iv.from_frac(F(10000, 9999)))
    assert mass == F(7057651086714753, 2**56)
    original_head = a6.iv_lemma46_layercake
    a6.iv_lemma46_layercake = lower_head_floor()
    original_track = a6.verify_full_track
    src = getsource(original_track)
    old = "    c_cur = avail.lo_iv().sqrt().lo_iv()"
    assert src.count(old) == 1
    patched = "    avail = avail - Iv.pow2(-30)\n    assert avail.gt(Iv.from_int(0))\n" + old
    spacing = "        assert Q_r * LOG2_3_HI + Delta_S"
    assert src.count(spacing) == 1
    src = src.replace(spacing, "        assert 1000*d_r <= 123*D_cur and (1 << 27)*Delta_S < D_cur\n" + spacing)
    space = {}
    exec(compile(src.replace(old, patched), "<section 24 positive-measure selector>", "exec"), vars(a6), space)
    a6.verify_full_track = space["verify_full_track"]
    try:
        tail = a6.compute_phase3_closed_ret_constant()
        row = a6.verify_full_track(
            "B5-R2 at the d=777*2^58 bridge period", 69,
            693*(1 << 58), F(4, 33), F(1123, 1000), mass,
            4412, "(152/256, 161/256]", F(9, 256), F(1, 2),
            F(85, 100), F(85, 100), F(14, 100), 252, def0, tail,
        )
    finally:
        a6.verify_full_track = original_track
        a6.iv_lemma46_layercake = original_head
        a6.IV_LN_DF_B = ln_df
    d = int(row["d0"])
    k, L = 7071*d//10000, 615000000000000
    assert d == 777 << 58
    assert int(row["fix5_section_8_and_downstream"]["prop_7_4_B_Jc_bit_length"]) < 761
    assert F(row["fix6_phase3_tail"]["Z_final_lo"]) - F(1, 2**29) - F(1, 2**32) > F(1, 205)
    assert 2*6395*L**3*(k-1) > 10**7*(d+2)*(d+k+1)*(d+2*k+268)
    assert L+1 < 5*(1 << 54) and k < 1 << 78  # Compare with §21–22.
    assert 3**20 < 2**35 and (1 << 105)//2 - 2 > 60000  # §20 census boundary.
    assert 3**2 * F(7, 4) * 16 < 4 * 9**2 and 205**2 < 2**16
    lam = F(9999, 10000)
    assert F(221, 100) / lam**2 + F(1, 10**6) < F(22105, 10000)
    assert F(43, 20) / lam**2 + F(1, 10**6) < F(21505, 10000)
    assert 3**200 < 2**317
    assert 200*(8*k).bit_length()+317*L < 200*2**50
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
    bridge = env["verify_w2_theorem"]("b5_r2_period_777x2pow58_bridge", d, L, k, 50, constants)
    assert bridge["C_cert"] > F(6395, 10**7)
    assert (1 << 50) - L > (8*k).bit_length()
    assert F(2123*123*317, 10**6*200) + F(1, 2**27) - F(83, 200) < -F(1, 1000)
    assert F(97, 50) / lam**2 + F(1, 10**6) < F(1941, 1000)
    assert 3**134 > 2**212
    klog = a6.Iv.from_int(k)*a6.iv_log2(a6.Iv.from_int(3))
    discount = klog.floor_lo_int()
    assert klog.lt(a6.Iv.from_int(discount+1))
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
            "coefficient_gt": "6395/10000000",
            "tower_ceiling": 50,
            "pure_quadratic_log2_denominator_addend": 361,
            "seed_log2_discount": str(discount),
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
