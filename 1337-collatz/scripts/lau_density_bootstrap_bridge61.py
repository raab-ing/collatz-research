#!/usr/bin/env python3
"""Exact B5-R2 bootstrap replay at the full-support 2^84 bridge period."""
import json
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from fractions import Fraction as F

import lau_density_l2_coupling as a6


def certificate():
    mass, _ = a6.verify_q8_window_fix2()
    def0 = a6.iv_fixed_len_deficit(16544, 1600)
    ln_df = a6.IV_LN_DF_B
    a6.IV_LN_DF_B = a6.iv_ln(a6.Iv.from_int(102405306002))
    try:
        tail = a6.compute_phase3_closed_ret_constant()
        row = a6.verify_full_track(
            "B5-R2 at the d=2^84 bridge period", 85,
            15*(1 << 80), F(1, 15), F(28, 25), mass,
            4412, "(19/32, 20/32]", F(1, 32), F(2, 5),
            F(85, 100), F(85, 100), F(14, 100), 160, def0, tail,
        )
    finally:
        a6.IV_LN_DF_B = ln_df
    d = int(row["d0"])
    k, L = d, 5*(1 << 58)
    assert d == 1 << 84
    assert int(row["fix5_section_8_and_downstream"]["prop_7_4_B_Jc_bit_length"]) < 761
    assert F(row["fix6_phase3_tail"]["Z_final_lo"]) - F(1, 2**29) - F(1, 2**32) > F(1, 2**4)
    assert 6397*L**3*(k-1) > 10**7*(d+2)*(d+k+1)*(d+k+2)
    assert 3**200 < 2**317
    assert 200*(8*k).bit_length()+317*L < 200*2**61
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
    bridge = env["verify_w2_theorem"]("b5_r2_period_84_bridge", d, L, k, 61, constants)
    assert bridge["C_cert"] > F(6397, 10**7)
    assert (1 << 61) - L > (8*k).bit_length()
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
            "coefficient_gt": "6397/10000000",
            "tower_ceiling": 61,
            "census_log2_denominator_addend": 186,
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
