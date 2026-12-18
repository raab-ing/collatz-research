#!/usr/bin/env python3
"""Replay the §64 H24 track at tower 32 with the H <= 26 multi-threshold Fourier ladder and the coupling-free window.

Starting from §64 (scripts/lau_density_grand33_small_mass.py), only inputs, the period, the seed
window and the tower target change:
  * D_F^eff(b) at A_b = 173/100: 821384 -> 267293.  The H <= 26 zero-Case-3 B3 ladder with the
    geometric lift (m >= ceil(153 lo/485) on a band of gap >= lo) and the multi-threshold B3.5 base
    case gives D_F^eff = 26729209545467/100000000 < 267292.0955 (tables H = 0, 10, 22, 25, 26).
  * Raw window mass M0 >= 576722/10^9 -> 349141/500000000, certified for every block length
    D >= 343 by scripts/lau_density_window_ind.py.
  * D0 = 809000000000, delta_1 = floor(1232 D0/10000), d = 908668800000; L = 1559900000.
  * R = 309 finite propagation blocks (the smallest R with delta_R > 2^88), so J_c = 1330.
  * Seed tower target 33 -> 32 and the count ceiling 8k3^L < 2^(2^32).
Every other §64 parameter and assert is unchanged.  Every source edit is guarded by count == 1.
"""
from fractions import Fraction
from inspect import getsource
import json
import lau_density_grand33 as core
import lau_density_grand33_phase_round as phase
import lau_density_grand33_small_guard as guard

DF_B = 267293
DF_EFF = Fraction(26729209545467, 100000000)   # certified D_F^eff(173/100) = 267292.0955 (H <= 26, multi-threshold)
M0_LO = Fraction(349141, 500000000)
D0, D = 809000000000, 908668800000
L = 1559900000
R = 309                             # finite propagation blocks (§64: 305)
E = 32

TAIL = """    # §41 square-mass budget without a fixed fraction floor.
    eta = (c_cur / Iv.from_int(30)).lo_iv()
    assert d_prev.le_iv(eta)
    H = (c_cur + eta).hi_iv()
    Z_final_lo = (c_cur.sq() - H * alpha_tail_sum - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-26))
    c_final = Z_final_lo.sqrt().lo_iv()
    assert (H * alpha_J1_base + beta_J1_base).le_iv(Iv.from_int(2)*eta*c_final)

"""


def certificate():
    assert DF_EFF <= DF_B < DF_EFF + 1
    assert D == D0 + (D0 * 1232) // 10000
    fn = guard.r.base.c.certify_composed_theorem
    p = getsource(fn)
    tail = p[p.index("    c_half = "):p.index("    # 5. Downstream")]
    g = getsource(guard.certificate)
    # D0 and d go last, so that their digits cannot collide with the shorter anchors.
    for old, new in [
        ("1,55", "1,115"),
        ("F(19,8), F(15)", "F(19,8), F(123,8)"),
        ("9500000", "55000000"),
        ("2**60", "2**65"),
        ('"201"', '"206"'),
        ("4250000000000", str(D0)),
        ("4773600000000", str(D)),
    ]:
        assert g.count(old) == 1
        g = g.replace(old, new)
    edits = [
        ("V.from_frac(F(1,120000))", "V.from_frac(F(1,240000))"),
        ("F(7,1000)", "F(74,10000)"),
        ("M0_lo=F(576722,10**9)", f"M0_lo=F({M0_LO.numerator},{M0_LO.denominator})"),
        ('cfg["DF_b"], cfg["A_b"]', f'{DF_B}, cfg["A_b"]'),
        ('P["eps_A3_lo_iv"], L, k, 33)', f'P["eps_A3_lo_iv"], L, k, {E})'),
        ("317*L < 200*2**33", f"317*L < 200*2**{E}"),
    ]
    if R != 305:
        # Smallest R with delta_R > 2^88 at this period; J_c = R + 1 + 1020 moves with it.
        edits += [("43, 305, 1020", f"43, {R}, 1020"), ('P["Jc"] == 1326', f'P["Jc"] == {R + 1021}')]
    ins = "".join(f"    assert source.count({a!r}) == 1\n    source = source.replace({a!r}, {b!r})\n"
                  for a, b in edits)
    old = "    # Add the comparison"
    assert g.count(old) == 1
    g = g.replace(old, ins + old)
    anchor = "        (WIDTH, SEGMENTED),"
    repl = "        (" + repr(tail) + "," + repr(TAIL) + "),\n" + anchor
    g = g.replace(old, f"    assert source.count({anchor!r}) == 1\n"
                       f"    source = source.replace({anchor!r}, {repl!r})\n\n" + old)
    assert g.count(old) == 1
    src = getsource(phase.certificate)
    env = {**vars(phase),
           "getsource": lambda f: g if f is guard.certificate else getsource(f)}
    exec(compile(src, "<H24 tower-32 composition>", "exec"), env)
    ans = env["certificate"](L)
    ans["seed"]["name"] = "Rounded 24-phase W1 integer-degree envelope with weak-L2 selector"
    P, S = ans["propagation"], ans["seed"]
    k = int(S["k"])
    assert P["D0"] == str(D0) and P["d0"] == str(D) and S["L"] == str(L)
    assert S["E_target"] == E and S["D_A"] == "2^(2^(2^32))"
    # log2 log2 D_A <= (5k).bit_length() + L log2 3 < 2^32, with log2 3 < 24727/15601.
    assert (5 * k).bit_length() + L * core.LOG2_3_HI < 2**E
    # Base-2 denominator exponent strictly below main's best: §96 (common width 4215699936,
    # k = 2858777204898, exponent 216 + 2b - R > 3(k_96 - 1)3^4215699936) and §95 (L = 4215900000,
    # k = 2786871296786).  Here 206 + 2b < 8k3^L <= (8/27)k3^(L+3) < 3(k_96 - 1)3^4215699936.
    assert L + 3 <= 4215699936 and k < 2 * (2858777204898 - 1)
    assert L + 3 <= 4215900000 and k < 2 * (2786871296786 - 1)
    assert ans["count"]["uniform_log2_addend"] == 206
    assert 3**58 > 240000 * 2**74
    ans["fourier_input"] = {"A_b": "173/100", "DF_b": DF_B,
                            "DF_eff": f"{DF_EFF.numerator}/{DF_EFF.denominator}",
                            "ladder": "H <= 26 zero-Case-3 B3, geometric lift + multi-threshold base case"}
    ans["window_input"] = {"M0_lo": f"{M0_LO.numerator}/{M0_LO.denominator}", "valid_for_D_ge": 343,
                           "source": "scripts/lau_density_window_ind.py"}
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
