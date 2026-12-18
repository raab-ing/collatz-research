#!/usr/bin/env python3
"""Replay the §34 composition with B3-b at the hoeff2 gate n0 = 2^43: D_A = 2^2^2^36.

Source patches to scripts/lau_density_composed.py (each guarded by src.count(old) == 1):
  * Phase-2 gate: h = ceil(sqrt(N ln n)) (Hoeffding), slice rest 2 n^-2, C_cond from the
    hoeff2 table below, certified here for every integer n in [2^43, GATE_N_TOP);
  * A1 interval-count pin 51 -> 17; census pins C0 = 33 / 81 / 22 and c*(t) range 2^35;
  * A3 constant-B bridge on d in (300, d(d0 + 1)] with Regime 4 on [d0 + 2, d0 + k];
  * the placeholder D_A asserts are replaced by the Prop. 7.4' bookkeeping below.
Run:  python3 scripts/lau_density_hoeff2_c43.py | cmp - results/lau-density-hoeff2-c43.json
"""
from fractions import Fraction as F
from inspect import getsource
from math import isqrt
import json
import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lau_density_composed as c  # noqa: E402

V = c.Iv

# ----------------------------------------------------------------------------- inputs
DF_B, A_B = 2884194, F(17, 10)                     # B3-eff b-input (§42)
DF_O, A_O = c.FOURIER_PROFILES["B5"]["DF_o"], c.FOURIER_PROFILES["B5"]["A_o"]
N0 = 1 << 43
D0 = 71396858946494                                # least D0 with floor(0.1232 D0) >= 2^43
ALPHA0, G_PROP = F(1232, 10000), F(11225, 10000)
X_EXP, Z0, Z1, KZ, D0_INIT = F(21, 20), F(8), F(24), F(6, 100), F(122, 1000)
R_PROP = 271        # first r with g^r 2^43 > 2^88 is 270; R = 270 + 1 (d_J1 = 2^88.18)
J_OFF, J_OFF_MIN = 1800, 1481
GATE_TABLE = [      # C_cond(n) = C of the last threshold <= n
    (1 << 43, F(1941, 1000)), (1 << 44, F(1939, 1000)), (1 << 45, F(242, 125)),
    (1 << 46, F(387, 200)), (1 << 47, F(967, 500)), (1 << 48, F(1933, 1000)),
    (1 << 49, F(483, 250)), (1 << 50, F(483, 250)), (1 << 51, F(483, 250)),
] + [(1 << e, F(1931, 1000)) for e in range(52, 64)]
GATE_N_TOP = 1 << 90
A1 = dict(D_step=17, p_cap=9, target_E=43)
A4 = dict(d_max=40, L=10 ** 14, target_E=48)
A3 = dict(L=36830000000, target_E=36)
A3_V0 = 33089       # A3 Lemma 2.1: u_1 >= v0, so S = log2(t1/t) < 2 v0 + 2k(3^L + 8)

# hoeff2 recipe: N = ceil(n log2 3) + 40, q = ceil(64 ln n), h = ceil(sqrt(N ln n)), eps = 10^-4
EPS, P_CAP, F_CAP, GAMMA, X_MIN = F(1, 10 ** 4), F(5001, 10 ** 4), F(9661, 10 ** 4), F(11, 5), F(38, 100)


def edited(fn, changes):
    src = getsource(fn)
    for old, new in changes:
        assert src.count(old) == 1, old[:60]
        src = src.replace(old, new)
    scope = {}
    exec(compile(src, f"<hoeff2 c43 {fn.__name__}>", "exec"), vars(c), scope)
    setattr(c, fn.__name__, scope[fn.__name__])
    return scope[fn.__name__]


# ----------------------------------------------------------------------------- hoeff2 gate
def gate_piece(na, nb, C):
    """Upper bound on C_cond(n) for every integer n in [na, nb], or None if a side condition fails.
    C_cond = RN C1/(1 - eps) + tau, RN = exp(q(q + 2h + 4)/(N - q)), tau = (40/sqrt eps) 1.5 n^(1 - gamma)."""
    I, fr = V.from_int, V.from_frac
    lnb = c.iv_ln(I(nb))
    q = I(64) * lnb + I(1)
    N_lo = fr(c.LOG2_3_LO) * I(na) + I(40)
    h = ((fr(c.LOG2_3_HI) * I(nb) + I(41)) * lnb).sqrt() + I(1)
    ok = ((h + I(2) + fr(P_CAP) * q).lt(fr(P_CAP - F(1, 2)) * N_lo)               # (N/2+h+2)/(N-q) < p_cap
          and (h + I(1) + fr(F(51, 100)) * (q + I(1))).lt(fr(F(1, 100)) * N_lo)    # Lemma 4.6(1) density
          and (N_lo - q).gt(I(2))
          and (h + I(22)).lt(fr(F(4, 5) - c.LOG2_3_HI / 2) * I(na))                # k+ < 4n/5
          and ((N_lo + I(1)) / I(2) - h - I(1)).gt(I(0)))                          # k- > 0
    if not ok:
        return None
    tau = I(40) / fr(EPS).sqrt() * fr(F(3, 2)) * c.iv_pow_frac(I(na), F(1) - GAMMA)
    rn = c.iv_exp(q * (q + I(2) * h + I(4)) / (N_lo - q))
    C_up = rn / (I(1) - fr(EPS)) * fr(c.C0_OFF) + tau
    return C_up if C_up.lt(fr(C)) else None


def certify_gate():
    I, fr = V.from_int, V.from_frac
    s3, s2 = I(3).sqrt(), I(2).sqrt()
    x46 = (I(49) + I(51) * s3) / (I(100) * s2)
    assert x46.lt(fr(F(39, 40))) and (I(1) / (s2 * (I(1) - x46))).lt(I(40))        # Lemma 4.6(1): E sqrt O <= 40
    assert ((I(1) + (s3 - I(1)) * fr(P_CAP)) / s2).le_iv(fr(F_CAP))                # E 3^(k/2) 2^(-q/2) <= f^q
    u = 1 - F_CAP
    assert 64 * (u + u * u / 2 + u ** 3 / 3) >= GAMMA > 1                          # f^q <= n^-gamma
    n0 = I(N0)
    xm = fr(X_MIN)
    assert ((xm + fr(c.c0_OFF)) / xm.sqrt()).lt(fr(F(3, 2)) * n0)                  # (x+c0)/sqrt x: max at an
    assert (fr(c.c0_OFF) / s2).lt((fr(F(3, 2)) - s2) * n0.sq())                    # endpoint of [x_min, 2n^2]
    ln0 = c.iv_ln(n0)
    assert ln0.ge_iv(I(4)) and ln0.gt(fr(F(40 + 64 - 1, 64)))                      # monotone extension
    rows = []
    bounds = [t for t, _ in GATE_TABLE[1:]] + [GATE_N_TOP]
    for (thr, C), top in zip(GATE_TABLE, bounds):
        assert C - c.c0_OFF >= X_MIN and thr < top
        stack, pieces = [(thr, top - 1)], 0
        while stack:
            a, b = stack.pop()
            if gate_piece(a, b, C) is not None:
                pieces += 1
                continue
            assert b > a and pieces < 10 ** 4, (a, b)
            m = isqrt(a * b)
            stack += [(m + 1, b), (a, m)]
        rows.append([str(thr), str(C), pieces, c.fmt_iv_hi(gate_piece(thr, thr, C), 8)])
    return {
        "recipe": {"N": "ceil(n log2 3) + 40", "q": "ceil(64 ln n)", "h": "ceil(sqrt(N ln n))",
                   "eps": str(EPS), "slice_rest": "2 n^-2 (Hoeffding)", "p_cap": str(P_CAP),
                   "f": str(F_CAP), "gamma": str(GAMMA), "x_min": str(X_MIN)},
        "table_columns": ["n_from", "C_cond", "interval_pieces_to_next_row", "C_ub_at_n_from"],
        "table": rows,
        "interval_cover_up_to": str(GATE_N_TOP),
        "monotone_extension_beyond": True,
    }


# ----------------------------------------------------------------------------- source patches
def install_patches():
    edited(c.get_C_cond_iv, [(
        "    if n_int >= (1 << 63):\n        return Iv.from_frac(Fraction(1935, 1000))\n"
        "    return Iv.from_frac(Fraction(1940, 1000))\n",
        "    assert n_int < GATE_N_TOP\n    return Iv.from_frac([C for thr, C in GATE_TABLE if thr <= n_int][-1])\n")])
    edited(c.iv_layercake_step, [
        ("    h_up = (Iv.from_int(128) * n_iv * iv_ln(n_iv)).sqrt() + Iv.from_int(1)\n",
         "    h_up = (N_up * iv_ln(n_iv)).sqrt() + Iv.from_int(1)\n"),
        ("        Iv.from_int(4) * iv_pow_int(n_iv, -16) + Iv.from_frac(C0_OFF) / (X_iv + c0_iv)\n",
         "        Iv.from_int(2) * iv_pow_int(n_iv, -2) + Iv.from_frac(C0_OFF) / (X_iv + c0_iv)\n"),
    ])
    edited(c.certify_seed_tier1_A1, [
        ("    assert D_step == 51 and p_cap == 9", "    assert D_step == 17 and p_cap == 9"),
        ("    assert worst_d == 51 and worst_p == 9\n", "    assert worst_d == 17 and worst_p == 9\n"),
    ])
    edited(c.certify_seed_tier3_A3, [
        ("    # Regime 3: (3 * L, 1000 * L] (exact check for EVERY integer d!)\n    m_reg3_max = 1000 * L\n",
         "    # Regime 3: exact check for EVERY integer d in [d(3L + 1), 300]\n"),
        ("    d_reg3_max = (m_reg3_max + r_main) // r1_main - 1\n", "    d_reg3_max = 300\n"),
        ("    # Regime 3b & Regime 4\n    m_reg3b_max = min(50_000 * L, (d0 + k) // 4)\n"
         "    assert m_reg3b_max > m_reg3_max and d0 + k > m_reg3b_max\n",
         "    # Constant-B bridge on d in (300, d(d0 + 1)]; Regime 4 on m in [d0 + 2, d0 + k]\n"),
        ("    d_min_3b = (m_reg3_max + 1 + r_main) // r1_main - 1\n"
         "    d_max_3b = (m_reg3b_max + r_main) // r1_main - 1\n"
         "    assert d_min_3b > 20  # W2_audit_comp1.md Section 4.6 explicit assertion!\n"
         "    C_raw_3b = universal_C_raw(d_min_3b, d_max_3b)\n"
         "    assert C_raw_3b * Fraction(L ** 3, m_reg3b_max ** 2) > 40\n\n"
         "    d_min_r4 = (m_reg3b_max + 1 + r_main) // r1_main - 1\n",
         "    d_min_r4 = (d0 + 2 + r_main) // r1_main - 1\n"),
        ("    assert C_cert * Fraction(L ** 3, (d0 + 2) ** 2) < 10\n",
         "    B_star = C_cert * Fraction(L ** 3, (d0 + 2) ** 2)\n"
         "    assert B_star < 10\n"
         "    # B(m) = B_star on [L + 2, d0 + 1] (Regimes 1-3 give > 20 there), C_cert L^3/m^2 above.\n"
         "    d_end = (d0 + 1 + r_main) // r1_main - 1\n"
         "    d_lo, n_blocks, min_ratio = d_reg3_max + 1, 0, None\n"
         "    while d_lo <= d_end:\n"
         "        if 4 * d_lo <= d_end:\n"
         "            d_hi = 2 * d_lo - 1\n"
         "        else:\n"
         "            d_hi = d_end if d_end - d_lo <= 4 else d_lo + (d_end - d_lo) // 2\n"
         "        beta_blk = universal_C_raw(d_lo, d_hi) * Fraction(L ** 3, (r1_main * d_hi) ** 2)\n"
         "        assert beta_blk - Fraction(1, 10 ** 10) > B_star, (d_lo, d_hi)\n"
         "        ratio = beta_blk / B_star\n"
         "        min_ratio = ratio if min_ratio is None or ratio < min_ratio else min_ratio\n"
         "        n_blocks += 1\n"
         "        d_lo = d_hi + 1\n"),
        ("    v0 = 33089\n    assert 212 + Fraction(25, 11) * (2 * v0 + 16 * k) < (1 << 200)\n", ""),
        ('        "d_min_3b": d_min_3b,\n',
         '        "bridge_d_range": [d_reg3_max + 1, d_end],\n'
         '        "bridge_blocks": n_blocks,\n'
         '        "bridge_min_ratio_lo": fmt_dec_frac(min_ratio, 6, round_up=False),\n'
         '        "B_star_lo": fmt_dec_frac(B_star, 6, round_up=False),\n'
         '        "margin_over_d0_lo": fmt_dec_frac(margin / d0, 6, round_up=False),\n'),
    ])
    edited(c.verify_module_6_E2_census, [
        ("        expected_C0=36,\n    )\n    res_std_drop", "        expected_C0=33,\n    )\n    res_std_drop"),
        ("        expected_C0=84,\n", "        expected_C0=81,\n"),
        ("        expected_C0=36,\n        pure_reg2=True,", "        expected_C0=22,\n        pure_reg2=True,"),
        ('    assert res_comp["C0"] + 5 < 100\n', ""),
        ("    assert (1 << 48) < L_a3 * LOG2_3_LO\n", "    assert (1 << 35) < L_a3 * LOG2_3_LO\n"),
        ('"C_max_zero_cost": "2^48",', '"C_max_zero_cost": "2^35",'),
        ('"zero_cost_to_DA_2_2_2_50": True,', '"zero_cost_to_DA_2_2_2_36": True,'),
    ])
    c.N0_MIN, c.GATE_TABLE, c.GATE_N_TOP = N0, GATE_TABLE, GATE_N_TOP


def da_bookkeeping(S0, a, b, X, C0, B_bits):
    """Prop. 7.4': with T = 3^X (X >= 1000), S = log2(t1/t) < S0 + aT and log2 D_A >= bT (2a < b):
    C0 + 5 + 2S + log2(1 + S ln 2) < 2aT + (2 S0 + C0 + 5 + bitlen(S0 + 1 + a) + 2X) <= bT and
    5 + B + S < aT + (5 + 2^B_bits + S0) <= bT, because 3^X - 2X >= 3^1000 - 2000."""
    assert X >= 1000 and 1 <= a and 2 * a < b
    assert 2 * S0 + C0 + 5 + (S0 + 1 + a).bit_length() + 2000 < 3 ** 1000
    assert 5 + 2 ** B_bits + S0 < 3 ** 1000
    return True


def raises(fn):
    try:
        fn()
    except AssertionError:
        return True
    return False


def compose(win, J_off):
    return c.certify_composed_theorem(
        name="hoeff2 gate n0 = 2^43, B3-b + B5-o, q = 13 window", DF_b=DF_B, A_b=A_B, DF_o=DF_O, A_o=A_O,
        win=win, D0_int=D0, alpha0_frac=ALPHA0, g_prop_frac=G_PROP, z0_frac=Z0, z1_frac=Z1, kz_frac=KZ,
        X_exp_frac=X_EXP, d0_init_frac=D0_INIT, target_E_1step=47, expected_C_acc=184, expected_C_ord=474,
        R_prop_steps=R_PROP, J_term_offset=J_off)


def certificate():
    d0 = D0 + (D0 * ALPHA0.numerator) // ALPHA0.denominator
    assert (D0 * 1232) // 10000 >= N0 > ((D0 - 1) * 1232) // 10000 and d0 == 80192951968702
    dj, r = N0, 0
    while dj <= 1 << 88:
        dj, r = (dj * G_PROP.numerator) // G_PROP.denominator, r + 1
    assert R_PROP == r + 1

    c.self_test_iv_engine()
    c.verify_module_1_lemma_4_3()
    win = c.verify_module_2_windows()[2]
    mod3 = c.verify_module_3_lemma_4_6()   # COMP1 gate C = 1.935 at n >= 2^63, used by Phase 3 (d > 2^88)
    gate = certify_gate()
    install_patches()

    P = compose(win, J_OFF)
    Pm = compose(win, J_OFF_MIN)
    try:
        compose(win, J_OFF_MIN - 1)
        raise RuntimeError("offset J_OFF_MIN - 1 passed")
    except AssertionError as e:
        why = traceback.extract_tb(e.__traceback__)[-1].line
    assert "T_Jc_up.lt(Iv.pow2(-29))" in why
    assert P["d0_int"] == d0 and P["Jc"] == 2072 and P["B_bits"] == 120

    cen = c.verify_module_6_E2_census(DF_B, A_B, P["Z_final_lo_iv"], D0, A3["L"])
    C0s = [cen[k]["C0"] for k in ("standalone_Z_29_1000", "standalone_Z_2_neg29", "composed_Z_final")]

    t0 = c.certify_seed_tier0_1step(D0, d0, target_E=47)
    m_a1 = d0 // 100
    ell_a1 = (1130 * (d0 + m_a1)) // (1000 * 18) + 10
    t1 = c.certify_seed_tier1_A1(D0, d0, m_a1=m_a1, ell_a1=ell_a1, **A1)
    k_a4 = 26 * A4["L"] - d0 + 10 ** 6
    t2 = c.certify_seed_tier2_A4(D0, d0, k=k_a4, **A4)
    k_a3 = (7071 * d0) // 10000
    a3 = (D0, d0, P["q_sel"], P["H0_up_iv"], P["eps_A3_lo_iv"])
    t3 = c.certify_seed_tier3_A3(*a3, k=k_a3, **A3)
    lower = {
        "tier_0_1step": raises(lambda: c.certify_seed_tier0_1step(D0, d0, target_E=46)),
        "tier_1_A1": raises(lambda: c.certify_seed_tier1_A1(
            D0, d0, m_a1=m_a1, ell_a1=ell_a1, **dict(A1, target_E=42))),
        "tier_2_A4": raises(lambda: c.certify_seed_tier2_A4(D0, d0, k=k_a4, **dict(A4, target_E=47))),
        "tier_3_A3": raises(lambda: c.certify_seed_tier3_A3(*a3, k=k_a3, **dict(A3, target_E=35))),
    }
    assert all(lower.values())

    # Prop. 7.4' with the largest census exponent and B < 2^120.
    # Tier 0: S < 4 D0 + 3 + 4 * 3^d0, log2 D_A >= 16 * 3^d0 (4 + 317 d0/200 < 2^47, 3^200 < 2^317).
    # Tier 3: S < 2 v0 + 16k + 2k * 3^L, log2 D_A >= 5k * 3^L (bitlen(5k) + L log2 3 < 2^36, asserted in A3).
    assert 3 ** 200 < 2 ** 317
    book = {
        "tier_0_1step": da_bookkeeping(4 * D0 + 3, 4, 16, d0, max(C0s), P["B_bits"]),
        "tier_3_A3": da_bookkeeping(2 * A3_V0 + 16 * k_a3, 2 * k_a3, 5 * k_a3, A3["L"], max(C0s), P["B_bits"]),
    }
    # Theorem 1.3' linear excess for n >= D_A t at D_A = 2^2^2^36: log(n/t) > U0 = 2^(2^36 - 1),
    # C_ord sqrt(log U0 / U0) < 2^(10 + 18 + 1 - 2^35) < 2^(-2^34).
    assert P["C_ord"] < 1 << 10 and 10 + 18 + 1 < (1 << 35) - (1 << 34)

    tier_keys = ("D_A", "log2_3_DA_ub")
    return {
        "claim": "D_A = 2^2^2^36 (A3 seed), 2^2^2^43 (A1), 2^2^2^47 (1-step); B < 2^120; clocks 184/474",
        "inputs": {
            "DF_b": DF_B, "A_b": str(A_B), "DF_o": DF_O, "A_o": str(A_O), "n0": N0, "D0": D0,
            "alpha0": str(ALPHA0), "g": str(G_PROP), "X_exp": str(X_EXP), "z0": str(Z0), "z1": str(Z1),
            "kz": str(KZ), "d0_init": str(D0_INIT), "R_prop_steps": R_PROP, "J_off": J_OFF,
            "window": {"q": win["q"], "y_star": win["y_star"], "M0_lo": str(win["M0_lo"]),
                       "rho_ub": str(win["rho_ub"]), "width": str(win["width"])},
        },
        "gate_hoeff2": gate,
        "module_3_comp1_gate_phase3": mod3,
        "composition": c._strip_iv_fields(P),
        "composition_min_offset": {
            "J_off": J_OFF_MIN, **{k: Pm[k] for k in ("Jc", "fix_4_2_log2_B_true_ub", "B_bits",
                                                     "fix_4_4_T_Jc_ub", "C_acc", "C_ord", "Z_final_lo")},
            "J_off_minus_1_fails": why.strip(),
        },
        "seed_tiers": {
            "tier_0_1step": {k: t0[k] for k in ("D_A", "log2_1step_enclosure")},
            "tier_1_A1": {**{k: t1[k] for k in tier_keys + ("intervals_checked", "s_min_lo")},
                          "m": str(m_a1), "ell": str(ell_a1)},
            "tier_2_A4": {**{k: t2[k] for k in tier_keys}, "d_max": A4["d_max"], "L": str(A4["L"]),
                          "k": str(k_a4), "audited": False},
            "tier_3_A3": {**{k: t3[k] for k in tier_keys + (
                "L", "k", "regime_3_d_range", "bridge_d_range", "bridge_blocks", "bridge_min_ratio_lo",
                "B_star_lo", "C_cert_lo", "margin_lo", "margin_over_d0_lo")}},
            "next_lower_tier_fails": lower,
        },
        "census_E2": {
            **{k: {kk: cen[k][kk] for kk in ("C0", "max_ratio_ub", "lt_1")}
               for k in ("standalone_Z_29_1000", "standalone_Z_2_neg29", "composed_Z_final")},
            "c_star": cen["fix_6_3_uniform_density_c_star"],
        },
        "D_A_bookkeeping": {"C0_used": max(C0s), "B_bits": P["B_bits"], **book},
        "theorem_1_3_linear_excess_ub": "< 2^(-2^34) for n >= D_A t at D_A = 2^2^2^36",
        "summary": {
            "d0": str(d0), "log2_d0": P["log2_d0_enclosure"], "Z_final_lo": P["Z_final_lo"],
            "Jc": P["Jc"], "log2_B_ub": P["fix_4_2_log2_B_true_ub"], "T_Jc_ub": P["fix_4_4_T_Jc_ub"],
            "clocks_C_acc_C_ord": [P["C_acc"], P["C_ord"]], "census_C0_std29_std2neg29_composed": C0s,
            "tiers": {"tier_0_1step": t0["D_A"], "tier_1_A1": t1["D_A"], "tier_2_A4_unaudited": t2["D_A"],
                      "tier_3_A3": t3["D_A"]},
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
