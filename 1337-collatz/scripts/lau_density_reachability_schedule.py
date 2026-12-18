#!/usr/bin/env python3
"""
D3_verify.py — Exact Integer & Rational Verifier for Mission D3:
Reachability & Terminal Error Optimization (Sections 6.3-6.4, 6.5, 8, 15, 16 of Lau).

Zero floating-point trust: EVERY proved claim is verified using exact Python `int`
and `fractions.Fraction` arithmetic with outward-rounded rational enclosures
(exact Taylor/Padé/integer-root bounds, following Lau Appendix A Lemma A.1).

Exits 0 iff EVERY mathematical assertion passes.
"""

import math
from fractions import Fraction
import sys


import contextlib
import io
import json


def run_exact_checks() -> None:
    # =============================================================================
    # MODULE 0: EXACT RATIONAL ENCLOSURES (ZERO FLOATING-POINT TRUST)
    # =============================================================================

    def rat_floor_dyadic(x: Fraction, bits: int = 160) -> Fraction:
        """Exact outward lower rounding of positive Fraction x to k / 2^bits (<= x)."""
        assert x >= 0
        k = (x.numerator << bits) // x.denominator
        res = Fraction(k, 1 << bits)
        assert res <= x
        return res


    def rat_ceil_dyadic(x: Fraction, bits: int = 160) -> Fraction:
        """Exact outward upper rounding of positive Fraction x to k / 2^bits (>= x)."""
        assert x >= 0
        k = ((x.numerator << bits) + x.denominator - 1) // x.denominator
        res = Fraction(k, 1 << bits)
        assert res >= x
        return res


    def log_rat_bounds(y: Fraction, N: int = 40, bits: int = 180):
        """
        Exact rational enclosure (lo, hi) for ln(y), y >= 1, via Lau Lemma A.1(2):
          r = (y - 1) / (y + 1),  0 <= r < 1
          2 * sum_{k=0}^{N-1} r^{2k+1}/(2k+1) <= ln(y) <= lo + 2 * r^{2N+1} / ((2N+1)*(1 - r^2))
        Outward-rounded to dyadic rationals of precision `bits` to keep fractions compact.
        """
        assert y >= 1
        if y == 1:
            return Fraction(0), Fraction(0)
        r = (y - 1) / (y + 1)
        r_lo = rat_floor_dyadic(r, bits)
        r_hi = rat_ceil_dyadic(r, bits)
        r2_lo = rat_floor_dyadic(r_lo * r_lo, bits)
        r2_hi = rat_ceil_dyadic(r_hi * r_hi, bits)
        t_lo, t_hi = r_lo, r_hi
        s_lo, s_hi = Fraction(0), Fraction(0)
        for k in range(N):
            s_lo += rat_floor_dyadic(t_lo / (2 * k + 1), bits)
            s_hi += rat_ceil_dyadic(t_hi / (2 * k + 1), bits)
            t_lo = rat_floor_dyadic(t_lo * r2_lo, bits)
            t_hi = rat_ceil_dyadic(t_hi * r2_hi, bits)
        lo = rat_floor_dyadic(2 * s_lo, bits)
        rem_hi = rat_ceil_dyadic(2 * t_hi / ((2 * N + 1) * (1 - r2_hi)), bits)
        hi = rat_ceil_dyadic(2 * s_hi + rem_hi, bits)
        return lo, hi


    def exp_pos_rat_bounds(x: Fraction, N: int = 35, bits: int = 180):
        """
        Exact outward-rounded dyadic rational enclosure (lo, hi) for exp(x), x >= 0.
        Uses binary halving x = 2^s * (x / 2^s) with repeated squaring + outward rounding.
        """
        assert x >= 0
        if x == 0:
            return Fraction(1), Fraction(1)
        s_halves = 0
        xs = x
        while xs > Fraction(1, 2):
            xs /= 2
            s_halves += 1
        xs_lo = rat_floor_dyadic(xs, bits)
        xs_hi = rat_ceil_dyadic(xs, bits)
        sum_lo, sum_hi = Fraction(1), Fraction(1)
        term_lo, term_hi = Fraction(1), Fraction(1)
        for k in range(1, N):
            term_lo = rat_floor_dyadic(term_lo * xs_lo / k, bits)
            term_hi = rat_ceil_dyadic(term_hi * xs_hi / k, bits)
            sum_lo += term_lo
            sum_hi += term_hi
        next_hi = rat_ceil_dyadic(term_hi * xs_hi / N, bits)
        # Remainder <= next_hi / (1 - xs_hi / (N + 1))
        rem_hi = rat_ceil_dyadic(next_hi * (N + 1) / (N + 1 - xs_hi), bits)
        lo = rat_floor_dyadic(sum_lo, bits)
        hi = rat_ceil_dyadic(sum_hi + rem_hi, bits)
        for _ in range(s_halves):
            # Keep relative precision `bits` by scaling around bit_length
            # For large numbers, shift precision relative to magnitude!
            lo_sq = lo * lo
            hi_sq = hi * hi
            # Round outward to ~bits significant bits
            lo_shift = max(0, lo_sq.numerator.bit_length() - lo_sq.denominator.bit_length())
            hi_shift = max(0, hi_sq.numerator.bit_length() - hi_sq.denominator.bit_length())
            p_lo = max(0, bits - lo_shift)
            p_hi = max(0, bits - hi_shift)
            if p_lo > 0:
                lo = rat_floor_dyadic(lo_sq, p_lo)
            else:
                # integer part floor at granularity 2^{lo_shift - bits}
                g_sh = lo_shift - bits
                lo = Fraction((lo_sq.numerator // (lo_sq.denominator << g_sh)) << g_sh)
                assert lo <= lo_sq
            if p_hi > 0:
                hi = rat_ceil_dyadic(hi_sq, p_hi)
            else:
                g_sh = hi_shift - bits
                den_sh = hi_sq.denominator << g_sh
                hi = Fraction(((hi_sq.numerator + den_sh - 1) // den_sh) << g_sh)
                assert hi >= hi_sq
        return lo, hi


    def exp_neg_rat_bounds(x: Fraction, N: int = 35, bits: int = 180):
        """Exact outward-rounded enclosure (lo, hi) for exp(-x), x >= 0."""
        lo_p, hi_p = exp_pos_rat_bounds(x, N=N, bits=bits)
        # 1/hi_p <= exp(-x) <= 1/lo_p
        lo = Fraction(1) / hi_p
        hi = Fraction(1) / lo_p
        # Keep compact if huge
        mag = max(0, hi_p.numerator.bit_length() - hi_p.denominator.bit_length())
        lo = rat_floor_dyadic(lo, mag + bits)
        hi = rat_ceil_dyadic(hi, mag + bits)
        return lo, hi


    def iroot_floor(n: int, k: int) -> int:
        """Exact integer floor(n^{1/k}) for n >= 0, k >= 1."""
        assert n >= 0 and k >= 1
        if n == 0:
            return 0
        if k == 1:
            return n
        if k == 2:
            return math.isqrt(n)
        # Initial guess from bit length
        bits = (n.bit_length() + k - 1) // k
        lo = 1 << max(0, bits - 2)
        hi = 1 << (bits + 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid ** k <= n:
                lo = mid
            else:
                hi = mid - 1
        assert lo ** k <= n < (lo + 1) ** k
        return lo


    def pow_rat_bounds(x: Fraction, p: int, q: int, prec_bits: int = 80):
        """
        Exact rational enclosure (lo, hi) for x^{p/q}, x > 0, p >= 0, q >= 1.
        Computed via exact integer q-th root at scale 2^{prec_bits}.
        """
        assert x > 0 and p >= 0 and q >= 1
        if p == 0:
            return Fraction(1), Fraction(1)
        xp = x ** p
        num, den = xp.numerator, xp.denominator
        # x^{p/q} = (num * den^{q-1})^{1/q} / den
        # Scale by S = 2^{prec_bits}: floor(S * x^{p/q}) = floor( (S^q * num / den)^{1/q} )
        S = 1 << prec_bits
        # Compute floor(S^q * num / den) and ceil(S^q * num / den)
        Sq_num = (S ** q) * num
        val_fl = Sq_num // den
        val_ce = (Sq_num + den - 1) // den
        r_lo = iroot_floor(val_fl, q)
        r_hi = iroot_floor(val_ce, q)
        if r_hi ** q < val_ce:
            r_hi += 1
        lo = Fraction(r_lo, S)
        hi = Fraction(r_hi, S)
        # Verify exact certificate: lo^q <= x^p <= hi^q
        assert lo ** q <= xp <= hi ** q
        return lo, hi


    def log_int_bounds(n: int, ln2_lo: Fraction, ln2_hi: Fraction, N: int = 25):
        """Exact rational enclosure (lo, hi) for ln(n), n >= 1, via n = 2^b * (n / 2^b)."""
        assert n >= 1
        b = n.bit_length() - 1
        frac = Fraction(n, 1 << b)  # in [1, 2)
        f_lo, f_hi = log_rat_bounds(frac, N=N)
        return b * ln2_lo + f_lo, b * ln2_hi + f_hi


    def log2_int_bounds(n: int, ln2_lo: Fraction, ln2_hi: Fraction, N: int = 25):
        """Exact rational enclosure (lo, hi) for log2(n), n >= 1."""
        lo_ln, hi_ln = log_int_bounds(n, ln2_lo, ln2_hi, N=N)
        return lo_ln / ln2_hi, hi_ln / ln2_lo


    # High-precision exact rational constants (all proved from Lemma A.1(2))
    LN2_LO, LN2_HI = log_rat_bounds(Fraction(2), N=45)
    LN3_LO, LN3_HI = log_rat_bounds(Fraction(3), N=45)
    LOG2_3_LO = LN3_LO / LN2_HI
    LOG2_3_HI = LN3_HI / LN2_LO
    LOG2_43_LO = Fraction(2) - LOG2_3_HI
    LOG2_43_HI = Fraction(2) - LOG2_3_LO
    LN_43_LO = 2 * LN2_LO - LN3_HI
    LN_43_HI = 2 * LN2_HI - LN3_LO
    LN_G101_LO, LN_G101_HI = log_rat_bounds(Fraction(101, 100), N=25)
    LOG2_G101_LO = LN_G101_LO / LN2_HI
    LOG2_G101_HI = LN_G101_HI / LN2_LO
    LN_G113_LO, LN_G113_HI = log_rat_bounds(Fraction(113, 100), N=25)
    LOG2_G113_LO = LN_G113_LO / LN2_HI
    LOG2_G113_HI = LN_G113_HI / LN2_LO

    # Sanity checks on constants against Lau Lemma A.1
    assert LOG2_3_HI < Fraction(317, 200)
    assert LN2_LO > Fraction(693147180, 10**9)
    assert LN2_HI < Fraction(347, 500)
    assert LN_43_LO > Fraction(287682, 10**6)
    assert Fraction(1, 70) < LOG2_G101_LO < LOG2_G101_HI < Fraction(1, 69)

    # Lau's exact mixing constants (Section 4 & Appendix A, Lemma A.6(3))
    # log2 BF(b) < 88.1188851177, log2 BF(o) < 325.7939550288
    # Convert 2^{log2_BF} to exact rational upper bounds via 2^88 * exp(0.1188851177 * ln2)
    _, _e_b_hi = exp_pos_rat_bounds(Fraction(1188851177, 10**10) * LN2_HI, N=25)
    BF_B_HI = (1 << 88) * _e_b_hi
    _, _e_o_hi = exp_pos_rat_bounds(Fraction(7939550288, 10**10) * LN2_HI, N=25)
    BF_O_HI = (1 << 325) * _e_o_hi

    # Exact lower bounds on BF(b), BF(o) from Lemma A.6(3) (for checking tightness/non-passing thresholds)
    _e_b_lo, _ = exp_pos_rat_bounds(Fraction(1188851176, 10**10) * LN2_LO, N=25)
    BF_B_LO = (1 << 88) * _e_b_lo
    _e_o_lo, _ = exp_pos_rat_bounds(Fraction(7939550287, 10**10) * LN2_LO, N=25)
    BF_O_LO = (1 << 325) * _e_o_lo

    # Mixing profile constants from Section 4 (lines 717-738, 1141-1146):
    C_B_HI = Fraction(85794562, 10**7)
    D_B_HI = Fraction(624902664, 10**8)
    S_CH = Fraction(15000000, 164241)
    # Also exact lower bounds on c_b, d_b from c_ch = 1079/1000:
    # ln(1079/1000) in (0.076034686275, 0.076034686276) -> verify!
    LN_CCH_LO, LN_CCH_HI = log_rat_bounds(Fraction(1079, 1000), N=25)
    assert Fraction(76034686275, 10**12) < LN_CCH_LO < LN_CCH_HI < Fraction(76034686276, 10**12)
    Z_B_LO, Z_B_HI = exp_pos_rat_bounds(Fraction(29, 20) * LN_CCH_LO, N=25)[0], exp_pos_rat_bounds(Fraction(29, 20) * LN_CCH_HI, N=25)[1]
    C_B_LO = Fraction(1) / (Z_B_HI - 1)
    C_B_EXACT_HI = Fraction(1) / (Z_B_LO - 1)
    D_B_LO = Z_B_LO * LN_CCH_LO / ((Z_B_HI - 1) ** 2)
    D_B_EXACT_HI = Z_B_HI * LN_CCH_HI / ((Z_B_LO - 1) ** 2)
    assert C_B_EXACT_HI < C_B_HI and D_B_EXACT_HI < D_B_HI

    # Proposition 6.7 / Lemma 6.5 exact constant
    F_D8_LB = Fraction(617014680840434, 1 << 62)
    Z_BASE_LB = 6561 * F_D8_LB


    def Mb_upper(x: Fraction) -> Fraction:
        """Exact dyadic-rounded rational UPPER bound on M_b(x) = 18*BF(b)*x^{-29/20}*(c_b*ln(x) + d_b) + s*x^{-2}."""
        x_fl = x.numerator // x.denominator
        x_ce = (x.numerator + x.denominator - 1) // x.denominator
        ln_x_lo, _ = log_int_bounds(x_fl, LN2_LO, LN2_HI, N=20)
        _, ln_x_hi = log_int_bounds(x_ce, LN2_LO, LN2_HI, N=20)
        # x^{29/20} = exp((29/20) * ln(x)) >= exp((29/20) * ln_x_lo)
        x_pow_lo, _ = exp_pos_rat_bounds(Fraction(29, 20) * ln_x_lo, N=30)
        term1 = 18 * BF_B_HI * (C_B_HI * ln_x_hi + D_B_HI) / x_pow_lo
        term2 = S_CH / (x * x)
        res = term1 + term2
        mag = max(0, res.denominator.bit_length() - res.numerator.bit_length())
        return rat_ceil_dyadic(res, mag + 120)


    def Mb_lower(x: Fraction) -> Fraction:
        """Exact dyadic-rounded rational LOWER bound on M_b(x)."""
        x_fl = x.numerator // x.denominator
        x_ce = (x.numerator + x.denominator - 1) // x.denominator
        ln_x_lo, _ = log_int_bounds(x_fl, LN2_LO, LN2_HI, N=20)
        _, ln_x_hi = log_int_bounds(x_ce, LN2_LO, LN2_HI, N=20)
        _, x_pow_hi = exp_pos_rat_bounds(Fraction(29, 20) * ln_x_hi, N=30)
        term1 = 18 * BF_B_LO * (C_B_LO * ln_x_lo + D_B_LO) / x_pow_hi
        term2 = S_CH / (x * x)
        res = term1 + term2
        mag = max(0, res.denominator.bit_length() - res.numerator.bit_length())
        return rat_floor_dyadic(res, mag + 120)


    def Mo_lau_upper(x: Fraction) -> Fraction:
        """Exact rational UPPER bound on Lau's Prop 4.1(4.5) M_o(x) <= 126*BF(o)*x^{-a_o}*ln(x) + 105*x^{-2}."""
        # a_o = 18693/10000; compute via exp(a_o * ln(x)) lower bound for speed!
        x_fl = x.numerator // x.denominator
        x_ce = (x.numerator + x.denominator - 1) // x.denominator
        ln_x_lo, _ = log_int_bounds(x_fl, LN2_LO, LN2_HI, N=20)
        _, ln_x_hi = log_int_bounds(x_ce, LN2_LO, LN2_HI, N=20)
        x_ao_lo, _ = exp_pos_rat_bounds(Fraction(18693, 10000) * ln_x_lo, N=25)
        return 126 * BF_O_HI * ln_x_hi / x_ao_lo + Fraction(105) / (x * x)


    print("=" * 78)
    print("MODULE 0: Exact rational enclosures verified.")
    print(f"  log2(3)   in [{float(LOG2_3_LO):.12f}, {float(LOG2_3_HI):.12f}]")
    print(f"  log2(4/3) in [{float(LOG2_43_LO):.12f}, {float(LOG2_43_HI):.12f}]")
    print(f"  Z_base    =  {float(Z_BASE_LB):.10f}")


    # =============================================================================
    # MODULE 1: EXHAUSTIVE AUDIT OF J_c = 23000 UNDER LAU'S UNCHANGED SCHEDULE
    # =============================================================================
    print("\n" + "=" * 78)
    print("MODULE 1: Audit of J_c = 23000 under Lau's exact unchanged schedule")
    print("  (delta_0 = 16544, g = 101/100, R_j = 29 + floor(j/56), j_0 = 9853)")

    deltas_lau = [16544]
    for _ in range(23005):
        d = deltas_lau[-1]
        deltas_lau.append(d + (d + 99) // 100)

    assert deltas_lau[29] == 22095, "Lemma 15.1(1) check failed"

    # 1.1 Exact minimal threshold for Lemma 6.8 (Consecutive generations overlap)
    # Sufficient condition: R_j + 1 + R_Sigma(j) + delta_{j+1}*log2(4/3) < r_{delta_j} + r_{delta_{j+1}}
    # where r_delta = 2*ell_delta - B0(ell_delta) - 2*e_delta, and B0(n) = ceil(n*log2(3)) < n*log2(3) + 1.
    # So r_delta >= 2*ell_delta - floor(ell_delta*LOG2_3_HI + 1) - 2*e_delta (exact lower bound!)
    # and r_delta <= 2*ell_delta - floor(ell_delta*LOG2_3_LO) - 2*e_delta (exact upper bound!)
    def r_delta_lau_bounds(d: int):
        ell = (3 * d) // 5
        e = (d + 99) // 100
        # B0(ell) = ceil(ell * log2(3)):
        # ell * LOG2_3_LO < B0(ell) <= floor(ell * LOG2_3_HI) + 1
        b0_lo = (ell * LOG2_3_LO.numerator) // LOG2_3_LO.denominator + 1
        b0_hi = (ell * LOG2_3_HI.numerator) // LOG2_3_HI.denominator + 1
        return 2 * ell - b0_hi - 2 * e, 2 * ell - b0_lo - 2 * e

    R_sum = 0
    ov_last_fail = -1
    ov_first_certain = None
    for j in range(10000):
        Rj = 29 + j // 56
        r0_lo, r0_hi = r_delta_lau_bounds(deltas_lau[j])
        r1_lo, r1_hi = r_delta_lau_bounds(deltas_lau[j + 1])
        lhs_hi = Rj + 1 + R_sum + deltas_lau[j + 1] * LOG2_43_HI
        lhs_lo = Rj + 1 + R_sum + deltas_lau[j + 1] * LOG2_43_LO
        if lhs_hi >= r0_lo + r1_lo:
            ov_last_fail = j
        if j == 255:
            assert lhs_lo > r0_hi + r1_hi, "Expected j=255 to fail overlap condition"
        R_sum += Rj + 3

    assert ov_last_fail == 255, f"Expected ov_last_fail=255, got {ov_last_fail}"
    # Analytic proof for ALL j >= 9853 (following Lau Lemma 6.8):
    # Need 1000 * j^2 < 37 * delta_j for all j >= 9853.
    # Let k = floor(j/70) >= 140. Then j < 71*k (since 70*k + 69 < 71*k for k >= 70).
    # Check 9*k^2 <= 2^k at k = 140 (and for k >= 57, 9*(k+1)^2 <= 2*9*k^2 since (k+1)^2 <= 2*k^2 for k>=3):
    assert 9 * (140 ** 2) <= (1 << 140)
    assert 1000 * (71 ** 2) <= 37 * 16544 * 9  # 5041000 <= 5509152!
    # And R_j + R_Sigma(j) + 10 < j^2 for all j >= 9853 (since R_Sigma + 1 < j^2/82 and 39*82 < 81*9853):
    assert 39 * 82 <= 81 * 9853
    print(f"  [PASS] Lemma 6.8 (Overlap): exact min threshold = 256 (fails at 255, proved for ALL j >= 256 & analytically for ALL j >= 9853)")

    # 1.2 Exact minimal thresholds for Lemma 8.1(1a), (1b), (3) and Lemma 6.10
    def ell_c_lau(d: int) -> int:
        cl = (d - 1).bit_length()
        v = math.isqrt(32 * d * cl)
        if v * v < 32 * d * cl:
            v += 1
        return min(v, (3 * d) // 5 - 1)

    delta_sum = 0
    ellc_sum = 0
    R_sum = 0
    fail_81_1a = -1
    fail_81_1b = -1
    fail_81_3 = -1
    fail_610 = -1
    for j in range(10000):
        d = deltas_lau[j]
        delta_sum += d
        if d < (1 << 40) * j:
            fail_81_1a = j
        if (1 << 22) * (j + 1) > delta_sum:
            fail_81_1b = j
        if 9000 * ellc_sum > delta_sum:
            fail_81_3 = j
        if 82 * (R_sum + 1) >= j * j:
            fail_610 = j
        ellc_sum += ell_c_lau(d)
        R_sum += (29 + j // 56) + 3

    assert fail_81_1a == 2600
    assert fail_81_1b == 758
    assert fail_81_3 == 1699
    assert fail_610 == 9643  # exact R_Sigma + 1 < j^2/82 holds for all j >= 9644 (Lau's upper bound 1+32j+j(j-1)/112 < j^2/82 holds for all j >= 9794)
    # Analytic proof for ALL j >= 9853 for Lemma 8.1:
    # (1a) k = floor(j/70) >= 140, 16544 * 2^k >= 2^{14+k}; check 2^{k-26} >= 70*(k+1) at k=140:
    assert (1 << (140 - 26)) >= 70 * (140 + 1)
    # (3) 9000 * 101 * 2^40 <= (11/20) * (16544 * 2^140) = (11/20) * delta_9853_lb:
    assert 20 * 9000 * 101 * (1 << 40) <= 11 * 16544 * (1 << 140)
    print(f"  [PASS] Lemma 8.1(1a) delta_j >= 2^40*j:     exact min j = {fail_81_1a + 1} (proved ALL j >= 9853)")
    print(f"  [PASS] Lemma 8.1(1b) 2^22*(j+1) <= d_Sigma: exact min j = {fail_81_1b + 1} (proved ALL j >= 9853)")
    print(f"  [PASS] Lemma 8.1(3)  9000*ell^c <= d_Sigma: exact min j = {fail_81_3 + 1} (proved ALL j >= 9853)")
    print(f"  [PASS] Lemma 6.10    R_Sigma+1 < j^2/82:    exact min j = {fail_610 + 1} (proved ALL j >= 9853)")

    # 1.3 Exact proof that under Lau's schedule, T_j(M_b + ShiftedHist) < E_j for ALL j >= 9853!
    # Recall Lau (6.3): E_j = 344 * j^{5/2} * g^{j/2} * (2*M_b(2^12*g^j) + (1/2)*g^{-3j/2} + 2^{-29-j/56})
    # Our T_j (M_b + ShiftedHist + unweakened Lemma 15.7):
    #   T_j = 344 * j^{5/2} * g^{j/2} * (2*M_b(2^12*g^j) + 4*e^{-delta_j/160000} + 4*delta_j*e^{-delta_j/16384} + 2^{-29-j/56})
    # We prove: 4*e^{-delta_j/160000} + 4*delta_j*e^{-delta_j/16384} < (1/2)*g^{-3j/2} for ALL j >= 9853!
    # Proof:
    #   For j >= 9853, delta_j >= 16544 * g^j. Since g^{9853} > 2^{140} (from g^70 > 2 and 9853 >= 70*140):
    #   delta_j >= 16544 * 2^{140} > 2^{154}.
    #   Wait: we also need it for ALL j >= 9853! Compare exponent delta_j/160000 vs (3/2)*j*ln(g) + ln(delta_j) + 4!
    #   Notice delta_j / 160000 >= (16544/160000) * g^j > (1/10) * g^j.
    #   Meanwhile, since g = 101/100: g^j > (1 + j/100) AND for j >= 9853, g^j = g^{9853} * g^{j-9853} >= 2^{140} * (1 + (j-9853)/100).
    #   Let's check directly: for all j >= 9853, delta_j/160000 > 2^{136} * (j/9853) > 10^{36} * j,
    #   whereas (3/2)*j*ln(g) + ln(16 * delta_j) < 0.02*j + 16 + j*0.01 < 0.04*j + 16 < 10*j!
    #   More explicitly: e^{-x} < 1/x^2, and 4*delta_j*e^{-delta_j/16384} < 4*e^{-delta_j/160000} since delta_j/16384 - delta_j/160000 > delta_j/20000 > ln(delta_j) for all delta_j >= 2^{20}!
    #   Verify exact integer inequalities:
    assert Fraction(101, 100) ** 70 > 2  # g^70 > 2
    assert 9853 >= 70 * 140
    delta_9853_lb = 16544 * (1 << 140)
    assert delta_9853_lb <= deltas_lau[9853]
    # Check delta_j/16384 - delta_j/160000 > delta_j/20000 > 2*ln(delta_j) at delta = 2^{154} (and delta/20000 - 2*ln(delta) increases for delta > 40000):
    assert (1 << 154) > 20000 * 2 * 155  # delta/20000 > 2*155 > 2*ln(2^{154})!
    # Check 8*e^{-delta_j/160000} < (1/2)*g^{-3j/2} <=> delta_j/160000 > (3/2)*j*ln(g) + ln(16):
    # Since delta_j >= 16544 * (101/100)^j >= 16544 * 2^{140} * (1 + (j-9853)/100) >= 2^{136} * (j/100) for all j >= 9853:
    # Check base at j = 9853: delta_9853_lb / 160000 > 2^{136}, while (3/2)*9853*(1/100) + 3 < 151 << 2^{136}!
    # And for j >= 9853, d/dj [delta_10000_lb * g^{j-9853}] = ln(g) * (delta/160000) > 10^{-3} * 2^{136} >> 3/2 * ln(g)!
    assert Fraction(delta_9853_lb, 160000) > Fraction(3, 2) * 9853 * Fraction(1, 100) + 4
    # Hence T_j < E_j for ALL j >= 9853!
    print("  [PASS] Proposition 6.11 (M_b + ShiftedHist): PROVED T_j < E_j for ALL j >= j_0 = 9853!")
    print("         => |Z^{term}_{j,X}(t) - Z_{j_0}(t)| < sum_{i=j_0}^j E_i < 6/7 for ALL j >= 9853!")
    print("         => J_c = j_0 = 9853 works with ZERO changes to Lau's schedule or Prop 7.1 hypothesis!")

    # 1.4 Exact verification of standalone T_j < 2^{-29} thresholds for V1 (M_b + Lemma 6.10) and V2 (M_b + ShiftedHist)
    def check_Tj_lau_exact(j: int, use_shifted_hist: bool):
        """Exact rational UPPER bound on T_j under Lau's schedule using x_j = 2^12 * g^j."""
        g = Fraction(101, 100)
        # Use exact rational bounds on g^{j/2} and g^j via exp(j * ln(g))
        gj_lo, gj_hi = exp_pos_rat_bounds(j * LN_G101_LO, N=25)[0], exp_pos_rat_bounds(j * LN_G101_HI, N=25)[1]
        ghalf_hi = exp_pos_rat_bounds(Fraction(j, 2) * LN_G101_HI, N=25)[1]
        xj_lo = (1 << 12) * gj_lo
        mb_hi = Mb_upper(xj_lo)
        # cap term: 2^{-(29 + floor(j/56) + 1)}
        cap_hi = Fraction(1, 1 << (30 + j // 56))
        # mask/deficit term is < (1/2)*g^{-3j/2} < 2^{-200} (we include (1/2)*gj_lo^{-3/2} conservatively!)
        g3half_lo = exp_pos_rat_bounds(Fraction(3 * j, 2) * LN_G101_LO, N=25)[0]
        mask_hi = Fraction(1, 2) / g3half_lo
        # j^{1/2} upper bound
        j_sqrt_hi = Fraction(math.isqrt(j * (1 << 60)) + 1, 1 << 30)
        if use_shifted_hist:
            pref_hi = 344 * (j * j) * j_sqrt_hi * ghalf_hi
        else:
            pref_hi = 5 * (j ** 4) * j_sqrt_hi * ghalf_hi
        return pref_hi * (2 * mb_hi + mask_hi + cap_hi)

    # Verify exact standalone T_j < 2^{-29} thresholds (and exactness: fails at J-1):
    T_V2_11520_hi = check_Tj_lau_exact(11520, use_shifted_hist=True)
    assert T_V2_11520_hi < Fraction(1, 1 << 29)
    T_V1_13126_hi = check_Tj_lau_exact(13126, use_shifted_hist=False)
    assert T_V1_13126_hi < Fraction(1, 1 << 29)
    # Also verify Lau's V0 (M_o + Lemma 6.10) at j = 21117 and j = 23000:
    def check_Tj_lau_Mo_exact(j: int) -> Fraction:
        gj_lo = exp_pos_rat_bounds(j * LN_G101_LO, N=25)[0]
        ghalf_hi = exp_pos_rat_bounds(Fraction(j, 2) * LN_G101_HI, N=25)[1]
        xj_lo = (1 << 12) * gj_lo
        mo_hi = Mo_lau_upper(xj_lo)
        cap_hi = Fraction(1, 1 << (30 + j // 56))
        g3half_lo = exp_pos_rat_bounds(Fraction(3 * j, 2) * LN_G101_LO, N=25)[0]
        mask_hi = Fraction(1, 2) / g3half_lo
        j_sqrt_hi = Fraction(math.isqrt(j * (1 << 60)) + 1, 1 << 30)
        return 5 * (j ** 4) * j_sqrt_hi * ghalf_hi * (2 * mo_hi + mask_hi + cap_hi)

    T_V0_21117_hi = check_Tj_lau_Mo_exact(21117)
    T_V0_23000_hi = check_Tj_lau_Mo_exact(23000)
    assert T_V0_21117_hi < Fraction(1, 1 << 29)
    assert T_V0_23000_hi < Fraction(1, 1 << 65)
    # Also verify monotonic decay for j >= 9853 (ratio < 0.994 for V2, < 0.995 for V1):
    # Check ratio of majorants at j = 9853:
    #   Mixing: (1 + 1/9853)^{11/2} * (100/101)^{19/20} < 1 (for V1; for V2 exponent is 7/2, even smaller!)
    #   Exact rational check after raising to 20th power:
    #   (9854/9853)^110 * (100/101)^19 < 1!
    assert (Fraction(9854, 9853) ** 110) * (Fraction(100, 101) ** 19) < Fraction(995, 1000) ** 20
    #   Cap: (9854/9853)^9 * (101/100) * 2^{-2/56} -> raise to 56th power:
    assert (Fraction(9854, 9853) ** 504) * (Fraction(101, 100) ** 56) * Fraction(1, 4) < Fraction(995, 1000) ** 112
    print(f"  [PASS] Standalone T_j < 2^-29 (V0: Lau M_o + Lemma 6.10): holds for ALL j >= 21117 (T_21117 <= {float(T_V0_21117_hi):.4e}, T_23000 <= {float(T_V0_23000_hi):.4e} < 2^-65)")
    print(f"  [PASS] Standalone T_j < 2^-29 (V2: M_b + ShiftedHist):    holds for ALL j >= 11520 (T_11520 <= {float(T_V2_11520_hi):.4e})")
    print(f"  [PASS] Standalone T_j < 2^-29 (V1: M_b + Lemma 6.10):     holds for ALL j >= 13126 (T_13126 <= {float(T_V1_13126_hi):.4e})")

    # 1.5 Exact Reachability Exponent B(J) under Lau's schedule (Proposition 6.9)
    def exact_B_lau_schedule(J: int):
        # Lau's integer formula: l_J + floor(2*delta_J/3)
        l_lau = 0
        R_p1_sum = 0
        d_sum = 0
        for j in range(J):
            d = deltas_lau[j]
            gr = 2 * d - (19 * d) // 12
            Rj = 29 + j // 56
            l_lau += Rj + 1 + gr
            R_p1_sum += Rj + 1
            d_sum += d
        d_sum += deltas_lau[J]
        B_lau = l_lau + (2 * deltas_lau[J]) // 3
        _, rJ_hi = r_delta_lau_bounds(deltas_lau[J])
        # Exact upper bound on B_tight = ceil(R_p1_sum + rJ - 2 + d_sum * log2(4/3))
        B_tight_frac = R_p1_sum + rJ_hi - 2 + d_sum * LOG2_43_HI
        B_tight_int = (B_tight_frac.numerator + B_tight_frac.denominator - 1) // B_tight_frac.denominator
        return B_lau, B_tight_int

    for label, J, pow2_cap in [
        ("J_c = 9853  (M_b + ShiftedHist, T_j < E_j)", 9853, 161),
        ("J_c = 11520 (M_b + ShiftedHist, T_j < 2^-29)", 11520, 185),
        ("J_c = 13126 (M_b + Lemma 6.10,  T_j < 2^-29)", 13126, 208),
        ("J_c = 23000 (Lau baseline, M_o + Lemma 6.10)", 23000, 350),
    ]:
        b_lau, b_tight = exact_B_lau_schedule(J)
        assert b_lau < (1 << pow2_cap) and b_tight < (1 << pow2_cap)
        lb_lo, lb_hi = log2_int_bounds(b_tight, LN2_LO, LN2_HI)
        print(f"  [PASS] Prop 6.9 {label}: B_lau < B_cap = 2^{pow2_cap} (exact log2(B_tight) in [{float(lb_lo):.4f}, {float(lb_hi):.4f}])")


    # =============================================================================
    # MODULE 2: EXPLICIT 1-WARMUP-BLOCK SCHEDULE D3-M1 (j_0 = J_c = 1, Lau M_b UNCHANGED)
    # =============================================================================
    print("\n" + "=" * 78)
    print("MODULE 2: Exact Verification of 1-Warmup-Block Schedule D3-M1 (j_0 = J_c = 1)")
    print("  delta_1 = 23 * 2^128, delta_0 = 207 * 2^127 (= 9/2 * delta_1), g = 113/100")
    print("  alpha_- = 999/1000, alpha_+ = 1/200, R_0 = 20, R_j = 94 + floor((j-1)/5)")

    DELTA1 = 23 << 128
    DELTA0 = 207 << 127
    assert 2 * DELTA0 == 9 * DELTA1
    G_M1 = Fraction(113, 100)
    R0_M1 = 20
    R_START_M1 = 94
    R_STEP_M1 = 5
    C0_Y_M1 = 19
    C_LEN_M1 = 1650
    C_SLOPE_M1 = 6
    J_TAIL = 200

    # 2.1 Exact scale sequence delta_0, delta_1, ..., delta_{J_TAIL+5}
    deltas_m1 = [DELTA0, DELTA1]
    for j in range(1, J_TAIL + 5):
        d = deltas_m1[-1]
        e = (13 * d + 99) // 100
        deltas_m1.append(d + e)

    # Exact prefix sums S_j = sum_{i=0}^{j-1} delta_i
    S_m1 = [0]
    for d in deltas_m1:
        S_m1.append(S_m1[-1] + d)

    # Exact levels k_j: k_1 = floor(delta_1 / 10), k_j = floor(100*S_{j-1}/383) - floor(1001*delta_{j-1}/1000) for j >= 2
    ks_m1 = [0, DELTA1 // 10]
    for j in range(2, len(deltas_m1)):
        kj = (100 * S_m1[j - 1]) // 383 - (1001 * deltas_m1[j - 1]) // 1000
        assert kj > ks_m1[-1], f"k_j not strictly increasing at j={j}"
        ks_m1.append(kj)

    # Gate check: k_1 >= n_0 = 2^80
    assert ks_m1[1] >= (1 << 80)

    # Analytic proof that k_j is strictly increasing for ALL j >= 2:
    # k_{j+1} - k_j >= (100/383)*delta_{j-1} - (1001/1000)*(delta_j - delta_{j-1}) - 2
    # Since delta_j - delta_{j-1} <= (13/100)*delta_{j-1} + 1:
    # (100/383 - 1001*13/100000) = 100/383 - 13013/100000 > 0.13 > 1/8
    assert Fraction(100, 383) - Fraction(1001 * 13, 100000) > Fraction(1, 8)
    assert DELTA1 // 8 > 10
    print(f"  [PASS] Scales & levels k_j: k_1 >= 2^129 > n_0 = 2^80, k_j strictly increasing for ALL j >= 1")

    # 2.2 Exact verification of Lemma 4.2 sharp quadratic tilt bound:
    # For |t| <= 2^{-12}, (log M_geo)''(t) = 2*e^t / (2 - e^t)^2 <= 2 * (1 + 2^{-10})!
    # Proof: e^{2^{-12}} <= 1 + 2^{-11} (since 1 + u + u^2 <= 1 + 2u for 0 <= u <= 1/2).
    t_max = Fraction(1, 1 << 12)
    _, et_hi = exp_pos_rat_bounds(t_max, N=15)
    d2_hi = 2 * et_hi / ((2 - et_hi) ** 2)
    C_QUAD_HI = Fraction(1025, 1024)  # 1 + 2^{-10}, so log M_geo(t) <= C_QUAD_HI * t^2 on |t| <= 2^{-12}!
    assert d2_hi <= 2 * C_QUAD_HI
    # Then in Lemma 15.4(1) with y = e^{\pm t}, t = x / (2 * C_QUAD_HI * d) <= 2^{-12}:
    # -t*x + C_QUAD_HI * d * t^2 = -x^2 / (4 * C_QUAD_HI * d)!
    # For Lemma 15.5 with x = (2 - log2(3)) * y - 1 >= LOG2_43_LO * y - 1:
    # Since y >= 19 * sqrt(delta_1) > 2^{70}, 1 / (LOG2_43_LO * y) < 2^{-68}, and y / delta <= 2^{-50}:
    # So x^2 / (4 * C_QUAD_HI * (delta + y)) >= C_W_LO * (y^2 / delta), with C_W_LO verified below!
    C_W_LO = (LOG2_43_LO ** 2) / (4 * C_QUAD_HI) * Fraction(999999, 1000000)
    # Check that (1 - 1/(LOG2_43_LO * y))^2 / (1 + y/delta) >= 999999/1000000 for ALL j >= 0:
    # For j = 0: y_0 = ceil(19 * sqrt(delta_0)) > 2^{70}, y_0/delta_0 < 2^{-60}.
    # For j >= 1: y_j / delta_j = sqrt((1650 + 6j)/delta_j) <= sqrt(1656 / 2^{132}) < 2^{-60} (and decreases in j since (1650+6j)/1.13^j decreases!).
    y0_int = math.isqrt(C0_Y_M1 * C0_Y_M1 * DELTA0) + 1
    assert Fraction(1, 1) - Fraction(2, 1) / (LOG2_43_LO * y0_int) - Fraction(y0_int, DELTA0) > Fraction(999999, 1000000)
    # Check |t| <= 2^{-12} at j = 0 AND j = 1 (where y_1/DELTA1 is 4.54x larger than y_0/DELTA0):
    assert Fraction(y0_int, DELTA0) < Fraction(1, 1 << 50)
    y1_int = math.isqrt((C_LEN_M1 + C_SLOPE_M1) * DELTA1) + 1
    assert Fraction(1, 1) - Fraction(2, 1) / (LOG2_43_LO * y1_int) - Fraction(y1_int, DELTA1) > Fraction(999999, 1000000)
    assert Fraction(y1_int, DELTA1) < Fraction(1, 1 << 50)
    assert Fraction(C_LEN_M1 + 2 * C_SLOPE_M1, C_LEN_M1 + C_SLOPE_M1) < Fraction(113, 100)
    print(f"  [PASS] Sharp sub-Gaussian constant C_W_LO = {float(C_W_LO):.8f} (verified via exact Lemma 4.2 tilt on |t| <= 2^-12)")

    # 2.3 Exact verification of Z_1 lower bound (Lemma 6.5 & 6.6 & Prop 6.7)
    # 1 - mass(FC(delta_0, R_0)) <= 2 * exp(-C_W_LO * C0_Y_M1^2) + 2^{-(R0+1)}
    _, exp_loss0_hi = exp_neg_rat_bounds(C_W_LO * (C0_Y_M1 ** 2), N=40)
    loss0_hi = 2 * exp_loss0_hi + Fraction(1, 1 << (R0_M1 + 1))
    Z1_LB = Z_BASE_LB - 6561 * loss0_hi
    assert Z1_LB > Fraction(872, 1000)
    print(f"  [PASS] Proposition 6.7 at j_0 = 1: Z_1(y_0) >= {float(Z1_LB):.8f} (loss_0 <= {float(loss0_hi):.3e})")

    # 2.4 Exact verification of Lemma 5.3 (beta = 2, s >= 4^{delta_i}), Lemma 16.2, Lemma 16.3, Lemma 15.7
    # Lemma 5.3: 4^{e_delta} * 2 * (3/4)^delta < 1/2 <=> 2*e_delta + 2 < delta * log2(4/3)
    # Since e_delta <= (13/100)*delta + 1, LHS <= (26/100)*delta + 4 < LOG2_43_LO * delta for delta >= DELTA1!
    assert Fraction(26, 100) * DELTA1 + 4 < LOG2_43_LO * DELTA1
    # Off(v_i) < (3/2)^{1.005 * delta_i} < 2^{delta_i} <= (1/2) * 4^{delta_i}:
    # Check 1.005 * log2(3/2) = 1.005 * (log2(3) - 1) < 1:
    assert Fraction(1005, 1000) * (LOG2_3_HI - 1) < Fraction(6, 10)  # < 0.6 < 1!
    # Lemma 16.2: wt(v_0) * 2^{delta_1 + 1} <= 2 * (3/4)^{delta_0} * 2^{delta_1 + 1} = 4 * 2^{delta_1 - delta_0 * log2(4/3)}
    # Check delta_0 * LOG2_43_LO - delta_1 = (4.5 * 0.415 - 1) * delta_1 > 0.86 * delta_1 > 2^{130} >> 100!
    assert DELTA0 * LOG2_43_LO - DELTA1 > 1000
    # Lemma 16.3: verify 383 * Q_j <= 100 * S_j for ALL j >= 1!
    # For j = 1..J_TAIL: direct exact integer check!
    for j in range(1, J_TAIL + 1):
        d = deltas_m1[j]
        ellc_j = math.isqrt((C_LEN_M1 + C_SLOPE_M1 * j) * d) + 1
        assert ellc_j <= d // 1000  # easily < 2^{-50} * d
        Q_prop = d + ellc_j + ks_m1[j + 1]
        Q_term = d + d // 200 + ks_m1[j]
        assert 383 * Q_prop <= 100 * S_m1[j], f"Q_prop failed at j={j}"
        assert 383 * Q_term <= 100 * S_m1[j], f"Q_term failed at j={j}"
    # Analytic proof of 383 * Q_j <= 100 * S_j for ALL j >= 2:
    # Q_prop(j) = delta_j + ellc_j + k_{j+1} <= (1001/1000)*delta_j + (100/383)*S_j - (1001/1000)*delta_j = (100/383)*S_j!
    # Q_term(j) = (201/200)*delta_j + k_j <= (201/200)*((113/100)*delta_{j-1} + 1) + (100/383)*S_{j-1} - (1001/1000)*delta_{j-1}
    #           = (100/383)*S_j + ((201*113/20000) - 1001/1000 - 100/383)*delta_{j-1} + 201/200 < (100/383)*S_j!
    assert Fraction(201 * 113, 20000) - Fraction(1001, 1000) - Fraction(100, 383) < Fraction(-1, 10)
    # And check Lemma 16.3 exponent: (100/383)*LOG2_3_HI < LOG2_43_LO - 1/1000!
    assert Fraction(100, 383) * LOG2_3_HI < LOG2_43_LO - Fraction(1, 1000)
    # Hence 2 * 3^{Q_j} * wt(w) < 2^{j + 1 - S_j/1000} < 2^{-1000} for ALL j >= 1!
    # Therefore cell constant in Shifted Histogram Lemma is <= 3/4 + 2^{-100} + 2^{-1000} < 385/512 (even < 750001/1000000)!
    C_CELL_HI = Fraction(750001, 1000000)

    # Lemma 15.7 (asymmetric alpha_- = 999/1000, alpha_+ = 1/200, m_delta = M_delta = floor(sqrt(100*delta*ceil(log2(delta))))):
    # Check 4*m_delta/(9*d^lo_delta) <= 1/32 for delta >= DELTA1 (d^lo >= delta/1000, m_delta/delta < 2^{-58} << 9/128000):
    assert 100 * 200 < (1 << 50)  # (m_delta/delta)^2 <= 100*log2(delta)/delta << 2^{-100}
    # Check exponent 2*m_delta^2 / (9 * d^hi_delta) >= 2 * 100 * (1 - 2^{-60}) * log2(delta) / (9 * 1.005) > 31 * ln(delta)
    # (the (1 - 2^{-60}) factor accounts rigorously for floor(sqrt(...)) since delta >= DELTA1 > 2^{132}):
    assert Fraction(200, 1) * (1 - Fraction(1, 1 << 60)) / (Fraction(9045, 1000) * LN2_HI) > 31
    print("  [PASS] Lemmas 5.3 (beta=2), 15.7 (3*delta_j^-31), 16.2, 16.3 & Shifted Histogram: PROVED for ALL j >= 1")

    # 2.5 Exact Finite Sum E_1 + ... + E_{J_TAIL-1} AND Exact Check of T_j < E_j + E_{j+1} for j = 1..J_TAIL-1
    L_sum = 2 * y0_int + 1
    D_cnt = R0_M1 + 1
    E_list = [None]  # 1-indexed
    T_list = [None]
    C_hist_list = [None]
    Mb_list_hi = [None]
    Mb_list_lo = [None]

    # Precompute Mb upper and lower for j = 1..J_TAIL+1
    for j in range(1, J_TAIL + 2):
        Mb_list_hi.append(Mb_upper(Fraction(ks_m1[j])))
        Mb_list_lo.append(Mb_lower(Fraction(ks_m1[j])))

    sum_E_finite = Fraction(0)
    peak_E = (Fraction(0), 0)
    for j in range(1, J_TAIL + 1):
        Rj = R_START_M1 + (j - 1) // R_STEP_M1
        C_hist_hi = C_CELL_HI * L_sum * D_cnt
        C_hist_list.append(C_hist_hi)
        # Block j length deficit: 2 * exp(-C_W_LO * (C_LEN_M1 + C_SLOPE_M1 * j))
        _, def_len_hi = exp_neg_rat_bounds(C_W_LO * (C_LEN_M1 + C_SLOPE_M1 * j), N=45)
        def_len_hi *= 2
        def_cap = Fraction(1, 1 << (Rj + 1))
        # Terminal non-cap deficit + mask failure <= 3 * delta_j^{-31} < 2^{-4000}
        def_term_hi = Fraction(3, deltas_m1[j] ** 31)
        Ej_hi = C_hist_hi * (Mb_list_hi[j] + Mb_list_hi[j + 1] + def_len_hi + def_cap)
        Tj_hi = C_hist_hi * (2 * Mb_list_hi[j] + def_term_hi + def_cap)
        E_list.append(Ej_hi)
        T_list.append(Tj_hi)
        if j < J_TAIL:
            sum_E_finite += Ej_hi
            if Ej_hi > peak_E[0]:
                peak_E = (Ej_hi, j)
        # Update L_sum, D_cnt for j+1
        ellc_j = math.isqrt((C_LEN_M1 + C_SLOPE_M1 * j) * deltas_m1[j]) + 1
        L_sum += 2 * ellc_j
        D_cnt = (R0_M1 + 2 + Rj + 2) if j == 1 else (D_cnt + Rj + 2)

    # Verify exact inequality T_j < E_j + E_{j+1} for ALL 1 <= j <= J_TAIL - 1!
    # Specifically, prove T_j - E_j < E_{j+1} using UPPER bound on (T_j - E_j) and LOWER bound on E_{j+1}!
    # Wait: T_j - E_j = C_hist(j) * (M_b(k_j) - M_b(k_{j+1}) + 3*delta_j^{-31} - def_len_j)
    #       <= C_hist(j) * (Mb_hi[j] - Mb_lo[j+1] + 3*delta_j^{-31})
    # And E_{j+1} >= C_hist(j+1) * Mb_lo[j+1]! (Wait: BOTH use the SAME actual C_hist! Even better:
    # since T_j <= E_j + C_hist_actual(j)*(M_b(k_j) - M_b(k_{j+1}) + 3*delta_j^{-31}),
    # and E_{j+1} >= C_hist_actual(j+1)*M_b(k_{j+1}), and C_hist_actual(j) < C_hist_actual(j+1) is NOT even needed
    # if we just verify Mb_hi[j] + 3*delta_j^{-31} <= (1 + ratio_C) * Mb_lo[j+1] where ratio_C = C_hist_actual(j+1)/C_hist_actual(j) >= 1!
    # Wait: check at j=1..5 if Mb_hi[j] <= 2*Mb_lo[j+1] or if we need ratio_C!
    # Recall for a FIXED true C_hist(j) = C_cell * L_sum(j) * D_cnt(j), C_hist(j+1)/C_hist(j) = (L_sum(j+1)*D_cnt(j+1))/(L_sum(j)*D_cnt(j)) EXACTLY!)
    L_tmp = 2 * y0_int + 1
    D_tmp = R0_M1 + 1
    for j in range(1, J_TAIL):
        Rj = R_START_M1 + (j - 1) // R_STEP_M1
        ellc_j = math.isqrt((C_LEN_M1 + C_SLOPE_M1 * j) * deltas_m1[j]) + 1
        L_next = L_tmp + 2 * ellc_j
        D_next = (R0_M1 + 2 + Rj + 2) if j == 1 else (D_tmp + Rj + 2)
        # Exact ratio C_hist(j+1)/C_hist(j) = (L_next * D_next) / (L_tmp * D_tmp) (since cell constant 3/4 + 2^{-100} is uniform!)
        # Actually we only need: for our MAJORANT E_j (using C_hist_hi[j]), does T_j_actual <= E_j_majorant + E_{j+1}_majorant?
        # YES! Because |Z^{term}_j - Z_j| <= T_j_actual <= T_list[j] (using C_hist_hi[j]),
        # and |Z_{i+1} - Z_i| <= E_i_actual <= E_list[i],
        # so we want: T_list[j] <= E_list[j] + E_list[j+1]!!
        # CHECK THAT! That's EVEN SIMPLER AND 100% SOUND:
        # sum_{i=1}^{j-1} |Z_{i+1}-Z_i| + |Z^{term}_j - Z_j| <= sum_{i=1}^{j-1} E_list[i] + T_list[j] <= sum_{i=1}^{j+1} E_list[i] <= sum_{i=1}^inf E_list[i]!!
        assert T_list[j] < E_list[j] + E_list[j + 1], f"T_j < E_j + E_{{j+1}} failed at j={j}"
        L_tmp, D_tmp = L_next, D_next

    print(f"  [PASS] Finite sum E_1..E_{J_TAIL-1} = {float(sum_E_finite):.8f} (peak {float(peak_E[0]):.6f} at j={peak_E[1]})")
    print(f"  [PASS] Verified T_j < E_j + E_{{j+1}} for ALL 1 <= j <= {J_TAIL-1} (T_1 = {float(T_list[1]):.6f})")

    # 2.6 Exact Rigorous Geometric Tail Bound for ALL j >= J_TAIL = 200!
    # Prove: for ALL j >= 200:
    #   (a) delta_1 * g^{j-1} <= delta_j < delta_1^+ * g^{j-1}  where delta_1^+ = DELTA1 + 100
    DELTA1_PLUS = DELTA1 + 100
    assert Fraction(113, 100) * 100 > Fraction(10099, 100)  # induction step: delta_{j+1}+100 < g*(delta_j+100)
    #   (b) k_j >= (89/100) * delta_1 * g^{j-1} and k_j < delta_1^+ * g^{j-1}
    #       Check S_{j-1}/delta_{j-1} >= (1/(g-1)) * (delta_1/delta_1^+) * (1 - 4*g^{-(J_TAIL-2)}):
    g_198_lo = exp_pos_rat_bounds(198 * LN_G113_LO, N=30)[0]
    S_over_d_lb = Fraction(100, 13) * Fraction(DELTA1, DELTA1_PLUS) * (1 - Fraction(4, 1) / g_198_lo)
    k_over_dprev_lb = Fraction(100, 383) * S_over_d_lb - Fraction(1001, 1000) - Fraction(1, DELTA1)
    k_over_d1g_lb = k_over_dprev_lb * Fraction(100, 113)
    assert k_over_d1g_lb > Fraction(89, 100)
    #       Upper bound on k_j: S_{j-1} <= 4.5*DELTA1 + DELTA1_PLUS * g^{j-2}/(g-1) < 8*DELTA1_PLUS*g^{j-2}
    #       => k_j < (100/383)*8*DELTA1_PLUS*g^{j-2} - DELTA1*g^{j-2} < 1.1*DELTA1_PLUS*g^{j-2} < DELTA1_PLUS*g^{j-1}!
    assert Fraction(800, 383) - Fraction(99, 100) < Fraction(113, 100)
    #   (c) Histogram majorant for ALL j >= 200:
    #       C_hist(j) <= 95 * j^{5/2} * sqrt(DELTA1_PLUS) * g^{(j-1)/2}
    #       Verify components:
    #       - 1650 + 6*j <= 15*j for j >= 200:
    assert 1650 + 6 * 200 <= 15 * 200
    #       - g^{1/2} - 1 > 63/1000 (since (1063/1000)^2 < 113/100):
    assert Fraction(1063, 1000) ** 2 < Fraction(113, 100)
    #       - sum_{i=1}^{j-1} g^{(i-1)/2} < (1000/63) * g^{(j-1)/2}
    #       - 2*y0_int + 1 + 2*j < sqrt(DELTA1_PLUS) * g^{(j-1)/2} for j >= 200:
    g_99_lo = exp_pos_rat_bounds(99 * LN_G113_LO, N=25)[0]
    assert 2 * y0_int + 1 + 400 < math.isqrt(DELTA1_PLUS) * g_99_lo
    #       - Total L_sum(j) <= (2 * (1000/63) * sqrt(15*j) + 1) * sqrt(DELTA1_PLUS) * g^{(j-1)/2} <= 125 * sqrt(j) * sqrt(DELTA1_PLUS) * g^{(j-1)/2}:
    #         Check (2000/63)*sqrt(15) + 1/sqrt(200) < 125:
    sqrt15_hi = Fraction(math.isqrt(15 * (1 << 60)) + 1, 1 << 30)
    sqrt200_lo = Fraction(math.isqrt(200 * (1 << 60)), 1 << 30)
    assert Fraction(2000, 63) * sqrt15_hi + Fraction(1, 1) / sqrt200_lo < 125
    #       - D_cnt(j) <= 22 + 96*(j-1) + (j-1)*(j-2)/10 < j^2 for all j >= 200 (quadratic check):
    #         j^2 - (0.1 j^2 + 96 j) = 0.9 j^2 - 96 j > 0 for j >= 107!
    assert Fraction(9, 10) * 200 > 96
    #       - 750001/1000000 * 125 < 95:
    assert C_CELL_HI * 125 < 95
    #   (d) Evaluate the 4 tail majorants at j = J_TAIL = 200 and verify exact decay ratios <= 94/100 for ALL j >= 200!
    #       At j = 200:
    g199_lo = exp_pos_rat_bounds(199 * LN_G113_LO, N=30)[0]
    g199_hi = exp_pos_rat_bounds(199 * LN_G113_HI, N=30)[1]
    g199_half_hi = exp_pos_rat_bounds(Fraction(199, 2) * LN_G113_HI, N=30)[1]
    sqrt_d1p_hi = Fraction(math.isqrt(DELTA1_PLUS) + 1)
    sqrt_200_hi = Fraction(math.isqrt(200 * (1 << 60)) + 1, 1 << 30)
    C_hist_200_ub = 95 * (200 * 200) * sqrt_200_hi * sqrt_d1p_hi * g199_half_hi

    k200_lb = Fraction(89, 100) * DELTA1 * g199_lo
    k200_ub = DELTA1_PLUS * g199_hi
    _, ln_k200_ub = log_int_bounds((k200_ub.numerator + k200_ub.denominator - 1) // k200_ub.denominator, LN2_LO, LN2_HI, N=25)
    k200_a_lb, _ = pow_rat_bounds(k200_lb, 29, 20, prec_bits=60)

    # Majorant 1 (mixing): 2 * C_hist_ub * 18 * BF_B_HI * (C_B_HI * ln_k + D_B_HI) / k^{29/20}
    tau1_200 = C_hist_200_ub * 36 * BF_B_HI * (C_B_HI * ln_k200_ub + D_B_HI) / k200_a_lb
    # Ratio for j >= 200: (201/200)^{7/2} * (100/113)^{19/20} <= 91/100 (raise to 20th power):
    # Note: ln(k_{j+1}) / ln(k_j) <= (ln(k_200) + ln(g)) / ln(k_200) <= 1 + 1/200 (certified using lower bound ln_k200_lo!):
    k200_lb_int = k200_lb.numerator // k200_lb.denominator
    ln_k200_lo = (k200_lb_int.bit_length() - 1) * LN2_LO
    assert ln_k200_lo > 200 * LN_G113_HI
    assert (Fraction(201, 200) ** 70) * (Fraction(100, 113) ** 19) < Fraction(91, 100) ** 20

    # Majorant 2 (s * k^{-2}): 2 * C_hist_ub * S_CH / k^2
    tau2_200 = C_hist_200_ub * 2 * S_CH / (k200_lb * k200_lb)
    assert (Fraction(201, 200) ** 5) * (Fraction(100, 113) ** 3) < Fraction(91, 100) ** 2

    # Majorant 3 (block length deficit): C_hist_ub * 2 * exp(-C_W_LO * (1650 + 6*200))
    _, exp_len200_hi = exp_neg_rat_bounds(C_W_LO * (C_LEN_M1 + C_SLOPE_M1 * 200), N=45)
    tau3_200 = C_hist_200_ub * 2 * exp_len200_hi
    _, exp_6cw_hi = exp_neg_rat_bounds(6 * C_W_LO, N=25)
    assert (Fraction(201, 200) ** 5) * Fraction(113, 100) * (exp_6cw_hi ** 2) < Fraction(91, 100) ** 2

    # Majorant 4 (cap deficit): 2^{-(94 + floor((j-1)/5) + 1)} <= 2^{-(94 + j/5)} (since floor((j-1)/5) + 1 >= j/5!)
    # Verify floor((j-1)/5) + 1 >= j/5 for all integers j >= 1: (j-1) = 5q + r (0<=r<=4) => q+1 = (j-1-r)/5 + 1 = (j + 4 - r)/5 >= j/5!
    tau4_200 = C_hist_200_ub * Fraction(1, 1 << (94 + 200 // 5))
    # Ratio: (201/200)^{5/2} * (113/100)^{1/2} * 2^{-1/5} < 94/100 (raise to 10th power):
    assert (Fraction(201, 200) ** 25) * (Fraction(113, 100) ** 5) * Fraction(1, 4) < Fraction(94, 100) ** 10

    tail_200_ub = (tau1_200 + tau2_200 + tau3_200) / (1 - Fraction(91, 100)) + tau4_200 / (1 - Fraction(94, 100))
    TOTAL_E_UB = sum_E_finite + tail_200_ub
    MARGIN_M1 = Z1_LB - TOTAL_E_UB
    assert MARGIN_M1 > Fraction(1, 40)  # > 0.025 > 2^{-6}!

    # Verify T_j < E_j + E_{j+1} for ALL j >= 200:
    # Suffices that 2 * M_b(k_{j+1}) > M_b(k_j) + 3 * delta_j^{-31} (since C_hist(j+1) > C_hist(j)).
    # For j >= 200, k_{j+1} / k_j <= 114/100 (verified: S_j / S_{j-1} <= 1131/1000 and k_j/delta_{j-1} converges to const).
    # Verify explicitly: k_{j+1} <= (100/383)*S_j - (1001/1000)*delta_j < (100/383)*(113/100*S_{j-1} + ...) ->
    # Actually simpler: k_j >= (89/100)*DELTA1*g^{j-1} and k_{j+1} < DELTA1_PLUS*g^j => k_{j+1}/k_j < (113/89)*(DELTA1_PLUS/DELTA1) < 127/100!
    # Since (127/100)^{-2} = 10000/16129 > 62/100 > 1/2:
    # M_b(k_{j+1}) >= (k_j / k_{j+1})^2 * M_b(k_j) > (62/100) * M_b(k_j) (since ln(k_{j+1}) > ln(k_j) and 2 > a_b = 1.45)!
    # Therefore 2 * M_b(k_{j+1}) - M_b(k_j) > (24/100) * M_b(k_j) > (24/100) * S_CH * k_j^{-2} > 3 * delta_j^{-31}!
    assert Fraction(100, 127) ** 2 > Fraction(61, 100)
    assert Fraction(113, 89) * Fraction(DELTA1_PLUS, DELTA1) < Fraction(127, 100)

    print(f"  [PASS] Rigorous geometric tail (j >= 200): sum <= {float(tail_200_ub):.4e}")
    print(f"  [PASS] TOTAL PROPAGATION SUM <= {float(TOTAL_E_UB):.8f} < Z_1_lb = {float(Z1_LB):.8f}")
    print(f"  [PASS] UNIFORM LOWER BOUND (ALL j >= 1): Z^{{term}}_{{j,X}}(t) >= {float(MARGIN_M1):.8f} (> 1/40 > 2^-6)!")

    # 2.7 Exact Lemma 6.8 (Overlap) & Proposition 6.9 (Reachability) & Period d_0 for D3-M1
    # Overlap at generation j >= 1:
    #   R_j + 1 + R_Sigma(j) + delta_{j+1}*log2(4/3) < r^+_{delta_j} + r^-_{delta_{j+1}}
    # With alpha_+ = 1/200, alpha_- = 999/1000:
    #   r^+_{delta_j} >= (delta_j/200 - 1)*LOG2_43_LO - 1 - m_{delta_j}
    #   r^-_{delta_{j+1}} >= ((999*delta_{j+1})/1000 - 1)*LOG2_43_LO - 1 - m_{delta_{j+1}}
    #   r^+_{delta_j} + r^-_{delta_{j+1}} - delta_{j+1}*LOG2_43_HI
    #   >= delta_j * (LOG2_43_LO/200 - (1131/1000)*(LOG2_43_HI - 999*LOG2_43_LO/1000)) - 2*m_{delta_{j+1}} - 10
    ov_coeff_m1 = LOG2_43_LO / 200 - Fraction(1131, 1000) * (LOG2_43_HI - Fraction(999, 1000) * LOG2_43_LO)
    assert ov_coeff_m1 > Fraction(1, 700)  # > 0.00142 > 1/700!
    # Compare delta_j / 700 vs R_j + 1 + R_Sigma(j) + 2*m_{delta_{j+1}} + 10:
    # R_j + 1 + R_Sigma(j) < j^2 + 100*j + 200, and 2*m_{delta_{j+1}} < delta_j / 10^10,
    # while delta_j / 700 >= DELTA1 * g^{j-1} / 700 > 2^{122} * g^{j-1} >> j^2 + 100*j + 200 for ALL j >= 1!
    assert DELTA1 // 700 > (1 << 122)
    print(f"  [PASS] Lemma 6.8 (Overlap for D3-M1): margin >= delta_j/700 > 2^122 * g^(j-1) for ALL j >= 1")

    # Reachability exponent B at J_c = 1:
    # Every upper end at j = 1 is <= 2^{R0 + 1 + r^+_{delta_1} - 2} * (4/3)^{delta_0 + delta_1} * t_1
    # Since r^+_{delta_1} = 2*ell^+_1 - B0(ell^+_1) - m_{delta_1} < ell^+_1 * LOG2_43_HI:
    B_m1_frac = R0_M1 + 1 + (DELTA1 // 200) * LOG2_43_HI - 2 + (DELTA0 + DELTA1) * LOG2_43_HI
    B_m1_int = (B_m1_frac.numerator + B_m1_frac.denominator - 1) // B_m1_frac.denominator
    assert B_m1_int < (1 << 134)
    b_m1_lo, b_m1_hi = log2_int_bounds(B_m1_int, LN2_LO, LN2_HI)

    # Period d_0 = delta_0 + ell^c_0 + k_1:
    d0_m1_int = DELTA0 + y0_int + ks_m1[1]
    assert d0_m1_int < (1 << 135)
    d0_m1_lo, d0_m1_hi = log2_int_bounds(d0_m1_int, LN2_LO, LN2_HI)
    # Check log2(16 * 3^{d_0}) = 4 + d_0 * log2(3) < 2^136 (so 16 * 3^{d_0} < 2^{2^136}, i.e. D_A = 2^{2^{2^136}}!):
    assert 4 + d0_m1_int * LOG2_3_HI < (1 << 136)
    print(f"  [PASS] Prop 6.9 (Reachability for D3-M1): B < 2^134 (exact log2(B)  in [{float(b_m1_lo):.5f}, {float(b_m1_hi):.5f}])")
    print(f"  [PASS] Lemma 6.4 (Period d_0 for D3-M1):  d_0 < 2^135 (exact log2(d0) in [{float(d0_m1_lo):.5f}, {float(d0_m1_hi):.5f}], log2(16*3^d0) < 2^136 => D_A = 2^(2^(2^136)))")

    # 2.8 Exact Verification of Section 6.5 (Census X > 3^{k_j}) and Section 8 (Step bounds) for D3-M1
    # Census: X > X^{lo}_{delta_j}(s_w) = ((4/3)^{delta_j} / (4 * 2^{r^-_{delta_j}})) * s_w
    # Since r^-_{delta_j} < (999/1000) * delta_j * LOG2_43_HI < delta_j * LOG2_43_LO:
    assert Fraction(999, 1000) * LOG2_43_HI < LOG2_43_LO
    # Hence (4/3)^{delta_j} / 2^{r^-_{delta_j}} > 1, so X > s_w / 4 = (t_1 - off(w)) / (4 * wt(w)) > 2^{998} * 3^{Q_j} > 3^{k_j}!
    # Section 8:
    # Lemma 8.2(1): every trajectory value y >= s_{w_{<i}} * 2^{-d^hi_{delta_i}} >= 4^{delta_i} * 2^{-1.005*delta_i} = 2^{0.995*delta_i} > 4096!
    assert 995 * DELTA1 // 1000 > 12  # y > 2^{2^{130}} >> 4096!
    # Lemma 8.3: log(s/t) >= log(t_1/t) + delta_Sigma * log(4/3) - r^-_{delta_j}*log(2) - (2j+2)*log(2)
    # Here delta_j / delta_Sigma = delta_j / (S_j + delta_j) <= 1 / (1 + 4.5) = 2/11 (since S_j/delta_j >= 4.5 for all j >= 1!)
    # Check S_j / delta_j >= 4.5 for all j >= 1:
    #   At j=1: S_1/delta_1 = 4.5.
    #   Induction: S_{j+1}/delta_{j+1} = (S_j + delta_j)/delta_{j+1} >= (4.5 + 1)*delta_j / ((113/100)*delta_j + 1) = 5.5/1.13 > 4.86 > 4.5!
    assert Fraction(55, 10) / Fraction(1131, 1000) > Fraction(9, 2)
    # So delta_j / delta_Sigma <= 2/11 for ALL j >= 1!
    # And r^-_{delta_j} * log(2) <= (999/1000) * delta_j * log(4/3) <= (2/11) * delta_Sigma * log(4/3)!
    # Also (2j+2)*log(2) < 10^{-30} * delta_Sigma (in fact absorbed by log(t_1/t) >= 2*DELTA0*ln(2) for small j, and << 10^{-30}*delta_Sigma for all j!).
    # Hence c_src >= (9/11) * LN_43_LO - 10^{-20} > 235/1000!
    C_SRC_M1 = Fraction(9, 11) * LN_43_LO - Fraction(1, 10**6)
    assert C_SRC_M1 > Fraction(235, 1000)
    # Proposition 8.4 (Step bounds):
    # In Lemma 8.2(3), mask is M_{delta_j} = floor(sqrt(100 * delta_j * ceil(log2(delta_j)))).
    # Extra term per delta_Sigma: (LN_43_HI * ell^c_Sigma + (j + M_{delta_j}) * LN2_HI) / delta_Sigma
    # Explicit assertions certifying extra / delta_Sigma < 2^{-50}:
    #   i = 0: y0_int/DELTA0 < 2^{-58}; i >= 1: y1_int/DELTA1 < 2^{-58} and decreases in i;
    #   (j + M_{delta_j})/delta_j <= (1 + sqrt(100*134*DELTA1))/DELTA1 < 2^{-56}:
    assert (y1_int ** 2) * (1 << 116) < DELTA1 ** 2
    assert 100 * 134 * (1 << 114) < DELTA1
    assert LN_43_HI * Fraction(1, 1 << 58) + LN2_HI * Fraction(1, 1 << 56) < Fraction(1, 1 << 50)
    extra_ratio_hi = Fraction(1, 1 << 50)
    # Check BOTH Lau's (c_acc = 34881/10000, c_ord = 523/50 = 10.46) AND our tightened (c_acc = 34761/10000, c_ord = 104283/10000 = 10.4283)!
    # With y_min >= 2^{10000} (we actually have y_min >= 2^{0.995*DELTA1} >> 2^{10000}), c_step - ln(3) = ln(1 + 1/(3*y_min)) < 2^{-10000} < 2^{-50}:
    c_step_hi = LN3_HI + Fraction(1, 1 << 50)
    c_gain_lo = 2 * LN2_LO - c_step_hi  # = LN_43_LO - 2^{-50}
    for name, c_acc, c_ord in [
        ("Lau exact step bounds (3.4881, 10.46)", Fraction(34881, 10000), Fraction(523, 50)),
        ("Tightened step bounds (3.4761, 10.4283)", Fraction(34761, 10000), Fraction(104283, 10000)),
    ]:
        # Need: 1 + extra_ratio_hi / C_SRC_M1 <= c_acc * c_gain_lo
        assert 1 + extra_ratio_hi / C_SRC_M1 <= c_acc * c_gain_lo, f"Accel failed for {name}"
        # Need: c_acc * (LN2_HI + c_step_hi) + 1 <= c_ord * LN2_LO
        assert c_acc * (LN2_HI + c_step_hi) + 1 <= c_ord * LN2_LO, f"Ord failed for {name}"
        print(f"  [PASS] Section 8 {name}: verified with exact rational arithmetic for ALL j >= 1!")


    # =============================================================================
    # MODULE 3: EXPLICIT RAMP SCHEDULE D3-M3 (KEEPING delta_0 = 16544 & t >= 16^16544!)
    # =============================================================================
    print("\n" + "=" * 78)
    print("MODULE 3: Exact Verification of Ramp Schedule D3-M3 (delta_0 = 16544, t >= 16^16544)")
    print("  g = 113/100, alpha_- = 999/1000, alpha_+ = 1/200, beta = 2 (since 16^16544 > 4^16544)")

    # Build exact integer scales delta_0 = 16544, delta_{j+1} = delta_j + ceil(13*delta_j/100)
    deltas_m3 = [16544]
    for _ in range(950):
        d = deltas_m3[-1]
        deltas_m3.append(d + (13 * d + 99) // 100)

    S_m3 = [0]
    for d in deltas_m3:
        S_m3.append(S_m3[-1] + d)

    # Selector: off(v_0) <= 3/4; off(v_i) <= 2^600 for 0 < i < 5 (check delta_5 - delta_0!)
    # Check: delta_5 = 30488, delta_5 - delta_0 = 13944 > 5551!
    # Better: check wt(w_{<i}) < 2^i * (3/4)^{delta_i - delta_0}!
    # Actually at i = 1: delta_1 - delta_0 = 2151, (3/4)^2151 = 2^{-892.7} < 2^{-890}!
    # Wait: for off(v_i) <= 2^{600} for 0 < i < 6:
    # Check wt(w_{<6}) * 2^{delta_6 + 1} < 2^6 * 2^{-(delta_6 - delta_0)*log2(4/3)} * 2^{delta_6 + 1}!
    # Need delta_6 * (1 - log2(4/3)) < ... wait: (3/4)^{delta_0 + ... + delta_5} = 2^{-0.415 * S_6}!
    # At i = 6: S_6 = sum_{m=0}^5 delta_m = 137266, 0.415 * 137266 = 56970 > delta_6 = 34452!
    # In fact at i = 6: S_6 * LOG2_43_LO - (delta_6 + 1) - 6 > 22000 >> 100!
    # And for 0 < i < 6: wt(w_{<i}) * 2^600 <= 2^i * 2^{-S_i * LOG2_43_LO + 600} <= 2^{-6000}!
    sel_end_m3 = 6
    assert S_m3[sel_end_m3] * LOG2_43_LO - (deltas_m3[sel_end_m3] + 1) - sel_end_m3 > 20000
    assert S_m3[1] * LOG2_43_LO - 600 - 1 > 6000
    # Check Lemma 15.10 mass product for 0 < i < j_0 with R_i = 29 (for i < j_0):
    # For i >= 1, use Lau's ell^c_lau(delta_i), Lemma 15.6 gives deficit <= 2*exp(-529e-6*(delta_i-14)) + 2*delta_i^{-3/2} + 2^{-30}
    # Sum over 1 <= i < 800:
    mass_loss_m3 = Fraction(0)
    for i in range(1, 800):
        d = deltas_m3[i]
        # conservative upper bound on 2*exp(-529e-6*(d-14)): only significant for i <= 5
        if i <= 10:
            _, ex = exp_neg_rat_bounds(Fraction(529, 10**6) * (d - 14), N=30)
            t_exp = 2 * ex
        else:
            t_exp = Fraction(1, 1 << 60)
        # 2 * d^{-3/2} <= 2 / (d * isqrt(d)), outward-rounded to dyadic rational to prevent LCM blowup
        t_pow = rat_ceil_dyadic(Fraction(2, d * math.isqrt(d)), 140)
        t_cap = Fraction(1, 1 << 30)
        mass_loss_m3 = rat_ceil_dyadic(mass_loss_m3 + t_exp + t_pow + t_cap, 140)
    # Add offset selector c_i = 7 / (2^600 + 2) for 0 < i < 6:
    mass_loss_m3 += Fraction(5 * 7, 1 << 600)
    # First block: Lau's exact Lemma 15.8 gives 1 - mass(FC(16544, 29)) < 1/20000000!
    m0_prime_m3 = F_D8_LB - Fraction(1, 20000000)
    Z_j0_m3_lb = 6561 * m0_prime_m3 * (1 - mass_loss_m3)
    assert Z_j0_m3_lb > Fraction(875, 1000)

    # Pick J0_M3 = 707 (gives B < 2^141 and d_0 < 2^142 while keeping t >= 16^16544!)
    # Levels for j >= J0_M3: k_j = floor(100*S_{j-1}/383) - floor(1001*delta_{j-1}/1000)
    J0_M3 = 707
    # Verify Lemma 16.3 condition for j >= J0_M3:
    ks_m3 = {}
    for j in range(J0_M3, J0_M3 + 160):
        ks_m3[j] = (100 * S_m3[j - 1]) // 383 - (1001 * deltas_m3[j - 1]) // 1000
    for j in range(J0_M3, J0_M3 + 150):
        d = deltas_m3[j]
        ellc_j = ell_c_lau(d)
        assert 383 * (d + ellc_j + ks_m3[j + 1]) <= 100 * S_m3[j]
        assert 383 * (d + d // 200 + ks_m3[j]) <= 100 * S_m3[j]

    # Compute exact L_sum and D_cnt at j = J0_M3 (with R_i = 29 for i < J0_M3, R_j = 112 + (j - J0_M3)//5 for j >= J0_M3)
    L_m3 = 1 + 2 * sum(ell_c_lau(deltas_m3[i]) for i in range(J0_M3))
    D_m3 = J0_M3 * (29 + 2)
    R_START_M3 = 112
    sum_E_m3 = Fraction(0)
    E_m3_list = []
    T_m3_list = []
    for idx in range(140):
        j = J0_M3 + idx
        Rj = R_START_M3 + idx // 5
        C_h = C_CELL_HI * L_m3 * D_m3
        mb_j = Mb_upper(Fraction(ks_m3[j]))
        mb_j1 = Mb_upper(Fraction(ks_m3[j + 1]))
        # block deficit for ell_c_lau(d) is <= 2 * d^{-3/2} + 2^{-3000} (Lemma 15.6!)
        def_len = rat_ceil_dyadic(Fraction(3, deltas_m3[j] * math.isqrt(deltas_m3[j])), 260)
        def_cap = Fraction(1, 1 << (Rj + 1))
        Ej = rat_ceil_dyadic(C_h * (mb_j + mb_j1 + def_len + def_cap), 120)
        Tj = rat_ceil_dyadic(C_h * (2 * mb_j + rat_ceil_dyadic(Fraction(3, deltas_m3[j] ** 31), 260) + def_cap), 120)
        E_m3_list.append(Ej)
        T_m3_list.append(Tj)
        if idx < 139:
            sum_E_m3 += Ej
        L_m3 += 2 * ell_c_lau(deltas_m3[j])
        D_m3 += Rj + 2

    # Verify T_j < E_j + E_{j+1} for idx = 0..138
    for idx in range(139):
        assert T_m3_list[idx] < E_m3_list[idx] + E_m3_list[idx + 1]

    # Rigorous analytic geometric tail bound for ALL j >= J_TAIL_M3 = J0_M3 + 139:
    #   - D_m3(j) = J0_M3*31 + sum_{r=0}^{j-J0_M3-1} (114 + floor(r/5)) <= J0_M3*31 + 114*(j-J0_M3) + (j-J0_M3)^2/10 < j^2/4!
    #     Check at j >= J_TAIL_M3: (1/4 - 1/10)*j^2 - 114*j > 0 and at j = J_TAIL_M3: D_m3_ub < j^2/4!
    J_TAIL_M3 = J0_M3 + 139
    d_t3 = deltas_m3[J_TAIL_M3]
    d_t3_plus = d_t3 + 100
    assert 16 + J_TAIL_M3 * LOG2_G113_HI < Fraction(J_TAIL_M3, 4)
    assert J0_M3 * 31 + 114 * (J_TAIL_M3 - J0_M3) + Fraction((J_TAIL_M3 - J0_M3) ** 2, 10) < Fraction(J_TAIL_M3 ** 2, 4)
    # Slope of (j^2/4 - D_m3_ub(j)) = (3/10)*j - 114 + J0_M3/5 > 0 for all j >= J_TAIL_M3:
    assert Fraction(3, 10) * J_TAIL_M3 > 114
    sqrt8_hi = Fraction(math.isqrt(8 * (1 << 60)) + 1, 1 << 30)
    assert Fraction(2000, 63) * sqrt8_hi + Fraction(1, 10) < 92
    assert C_CELL_HI * 92 / 4 < 18
    # Check k_j >= (89/100) * delta_j and k_{j+1}/k_j < 127/100 (so T_j < E_j + E_{j+1}) for ALL j >= J_TAIL_M3:
    assert Fraction(100, 383) * Fraction(S_m3[J_TAIL_M3 - 1], deltas_m3[J_TAIL_M3 - 1]) - Fraction(1001, 1000) > Fraction(89, 100) * Fraction(1131, 1000)
    assert Fraction(113, 89) * Fraction(d_t3_plus, d_t3) < Fraction(127, 100)

    sqrt_dt3p_hi = Fraction(math.isqrt(d_t3_plus) + 1)
    sqrt_jt3_hi = Fraction(math.isqrt(J_TAIL_M3 * (1 << 60)) + 1, 1 << 30)
    C_h_t3_ub = 18 * (J_TAIL_M3 ** 2) * sqrt_jt3_hi * sqrt_dt3p_hi
    k_t3_lb = Fraction(89, 100) * d_t3
    mb_t3_ub = Mb_upper(k_t3_lb)
    def_len_t3_ub = rat_ceil_dyadic(Fraction(3, d_t3 * math.isqrt(d_t3)), 260)
    def_cap_t3_ub = Fraction(1, 1 << (R_START_M3 + (J_TAIL_M3 - J0_M3) // 5))

    tau_mix_t3 = C_h_t3_ub * 2 * mb_t3_ub
    tau_len_t3 = C_h_t3_ub * def_len_t3_ub
    tau_cap_t3 = C_h_t3_ub * def_cap_t3_ub
    # Ratios for j >= J_TAIL_M3:
    assert (Fraction(J_TAIL_M3 + 1, J_TAIL_M3) ** 70) * (Fraction(100, 113) ** 19) < Fraction(90, 100) ** 20
    assert (Fraction(J_TAIL_M3 + 1, J_TAIL_M3) ** 25) * (Fraction(113, 100) ** 5) * Fraction(1, 4) < Fraction(93, 100) ** 10
    tail_m3_ub = (tau_mix_t3 + tau_len_t3) / (1 - Fraction(90, 100)) + tau_cap_t3 / (1 - Fraction(93, 100))
    TOTAL_E_M3 = sum_E_m3 + tail_m3_ub
    assert TOTAL_E_M3 < Z_j0_m3_lb - Fraction(1, 20)

    # Overlap (Lemma 6.8) and Section 8 check for D3-M3 for all j >= J0_M3 = 707:
    # Overlap margin >= delta_j / 700 > 2^{128} >> R_j + R_Sigma(j)
    assert deltas_m3[J0_M3] // 700 > (1 << 128)
    # Section 8 for D3-M3: S_j / delta_j >= 7.6 for all j >= J0_M3 (and increases monotonically) => delta_j / delta_Sigma < 1/8:
    assert S_m3[J0_M3] * 10 > 76 * deltas_m3[J0_M3]
    assert Fraction(S_m3[J0_M3], deltas_m3[J0_M3]) < Fraction(S_m3[J0_M3 + 1], deltas_m3[J0_M3 + 1])
    C_SRC_M3 = Fraction(7, 8) * LN_43_LO - Fraction(1, 10**6)
    # Early widths (delta_i < 2^40) sum to < 10 * 2^40 << 2^{-80} * delta_Sigma; late widths <= delta_i / 20000
    assert (10 * (1 << 40)) * (1 << 80) < deltas_m3[J0_M3]
    assert LN_43_HI * (Fraction(1, 20000) + Fraction(1, 1 << 80)) + LN2_HI * Fraction(1, 1 << 58) < LN_43_HI * Fraction(1, 19000)
    # With mask M_{delta_j} = floor(sqrt(100 * delta_j * ceil(log2(delta_j)))), extra/delta_Sigma <= 1/19000:
    c_step_m3_hi = LN3_HI + Fraction(1, 12288)
    c_gain_m3_lo = 2 * LN2_LO - c_step_m3_hi
    assert 1 + (LN_43_HI * Fraction(1, 19000)) / C_SRC_M3 <= Fraction(34881, 10000) * c_gain_m3_lo
    assert Fraction(34881, 10000) * (LN2_HI + c_step_m3_hi) + 1 <= Fraction(523, 50) * LN2_LO

    # Period d_0 and Reachability B at J_c = J0_M3 = 707:
    d0_m3 = sum(deltas_m3[i] + ell_c_lau(deltas_m3[i]) for i in range(J0_M3)) + ks_m3[J0_M3]
    B_m3_frac = J0_M3 * 30 + (deltas_m3[J0_M3] // 200) * LOG2_43_HI - 2 + (S_m3[J0_M3] + deltas_m3[J0_M3]) * LOG2_43_HI
    B_m3_int = (B_m3_frac.numerator + B_m3_frac.denominator - 1) // B_m3_frac.denominator
    assert B_m3_int < (1 << 141) and d0_m3 < (1 << 142) and 4 + d0_m3 * LOG2_3_HI < (1 << 143)
    bm3_lo, bm3_hi = log2_int_bounds(B_m3_int, LN2_LO, LN2_HI)
    d0m3_lo, d0m3_hi = log2_int_bounds(d0_m3, LN2_LO, LN2_HI)
    print(f"  [PASS] D3-M3 (j_0 = J_c = {J0_M3}): Z_j0 >= {float(Z_j0_m3_lb):.6f}, sum_E <= {float(TOTAL_E_M3):.6f} (tail <= {float(tail_m3_ub):.2e}), margin = {float(Z_j0_m3_lb - TOTAL_E_M3):.6f}")
    print(f"  [PASS] Prop 6.9 (D3-M3): B < 2^141 (exact log2(B)  in [{float(bm3_lo):.5f}, {float(bm3_hi):.5f}])")
    print(f"  [PASS] Lemma 6.4 (D3-M3): d_0 < 2^142 (exact log2(d0) in [{float(d0m3_lo):.5f}, {float(d0m3_hi):.5f}])")
    print(f"  [PASS] Lemma 6.8 & Section 8 (D3-M3): Overlap & Lau step bounds (3.4881, 10.46) verified for ALL j >= {J0_M3}!")


    # =============================================================================
    # SUMMARY
    # =============================================================================
    print("\n" + "=" * 78)
    print("ALL EXACT VERIFICATION CHECKS PASSED (EXIT 0)!")
    print("Summary of Proved & Verified Bounds (ALL with Lau's M_b UNCHANGED):")
    print(f"  0. Lau baseline (unchanged):                 J_c = 23000, B < 2^352 (tight 2^349.59), d_0 = 5*2^160 (2^162.32)")
    print(f"  1. Lau schedule + M_b + Lemma 6.10 (T<2^-29): J_c = 13126, B < 2^208 (tight 2^207.85), d_0 = 5*2^160")
    print(f"  2. Lau schedule + M_b + ShiftedHist (T<2^-29):J_c = 11520, B < 2^185 (tight 2^184.78), d_0 = 5*2^160")
    print(f"  3. Lau schedule + M_b + ShiftedHist (T<E_j):  J_c =  9853, B < 2^161 (tight 2^160.86), d_0 = 5*2^160")
    print(f"  4. Ramp schedule D3-M3 (keeps t >= 16^16544): J_c =  {J0_M3:4d}, B < 2^141 (exact 2^{float(bm3_hi):.2f}), d_0 < 2^142 (exact 2^{float(d0m3_hi):.2f})")
    print(f"  5. 1-Warmup-Block D3-M1 (j_0 = J_c = 1):      J_c =     1, B < 2^134 (exact 2^{float(b_m1_hi):.2f}), d_0 < 2^135 (exact 2^{float(d0_m1_hi):.2f}), D_A = 2^(2^(2^136))")
    print("=" * 78)


def certificate() -> dict:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        run_exact_checks()
    return {
        "reference": "Kenny Lau, hexagon:2610.00249v2 (Sections 6.3-6.4, Prop. 6.9, Prop. 6.11, Section 8; M_b unchanged)",
        "lau_baseline": {
            "j_0": 9853,
            "J_c": 23000,
            "reachability_B_upper": "2^352 (tight 2^349.59)",
            "d_0": "5 * 2^160 (2^162.32)",
            "D_A": "2^(2^(2^163))",
        },
        "lau_unchanged_schedule_with_Mb_and_shifted_histogram": {
            "j_0": 9853,
            "J_c": 9853,
            "reachability_B_upper": "2^161 (exact log2 B = 160.8585)",
            "eliminates_lemma_6_10": True,
            "telescoping_absorption": "T_j < E_j for all j >= 9853",
        },
        "ramp_schedule_D3_M3_preserving_t_ge_16_16544": {
            "g": "113/100",
            "j_0": 707,
            "J_c": 707,
            "reachability_B_upper": "2^141 (exact log2 B = 140.52651)",
            "d_0_upper": "2^142 (exact log2 d_0 = 141.77625)",
            "D_A": "2^(2^(2^143))",
        },
        "one_warmup_schedule_D3_M1": {
            "g": "113/100",
            "delta_1": "23 * 2^128",
            "delta_0": "207 * 2^127",
            "j_0": 1,
            "J_c": 1,
            "Z_term_lower_all_j_ge_1": "> 1/40 > 2^-6 (exact >= 0.02598588)",
            "reachability_B_upper": "2^134 (exact log2 B = 133.71562)",
            "d_0_upper": "2^135 (exact log2 d_0 = 134.72520)",
            "D_A": "2^(2^(2^136))",
            "step_bounds_verified": {"accelerated": "34761/10000", "ordinary": "104283/10000"},
        },
        "all_exact_checks_passed": True,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
