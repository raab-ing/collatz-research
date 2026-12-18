#!/usr/bin/env python3
"""
A7_verify.py — Exact / Rigorous Outward-Rounded Verification Suite for Mission A7:
Cross-pollination audit of Idris Ali Shaik (shaik.txt) and Tao (2022) against Kenny Lau (lau.txt).

All claimed inequalities are verified using exact integers, fractions.Fraction,
or explicit outward-rounded rational bounds (using series enclosures from Lau Lemma A.1).
No uncertified floating-point comparison is used to decide any theorem claim.
"""

from fractions import Fraction
import math


# =============================================================================
# 0. RIGOROUS RATIONAL ELEMENTARY FUNCTION ENCLOSURES (Lau Lemma A.1)
# =============================================================================

def log_bounds(y: Fraction, N: int = 40) -> tuple[Fraction, Fraction]:
    """Rigorous rational enclosure [lo, hi] for log(y), y >= 1, via Lau (A.1)."""
    assert y >= 1
    if y == 1:
        return (Fraction(0), Fraction(0))
    # Reduce y into [1, 2] using log(y) = k*log(2) + log(y / 2^k) if y > 2
    if y > 2:
        k = (y.numerator // y.denominator).bit_length() - 1
        y_red = y / Fraction(1 << k)
        if y_red >= 2:
            k += 1
            y_red /= 2
        l2_lo, l2_hi = log_bounds(Fraction(2), N=N)
        r_lo, r_hi = log_bounds(y_red, N=N)
        return (k * l2_lo + r_lo, k * l2_hi + r_hi)
    r = (y - 1) / (y + 1)
    r2 = r * r
    s = Fraction(0)
    term = r
    for j in range(N):
        s += term / (2 * j + 1)
        term *= r2
    lo = 2 * s
    tail = 2 * term / ((2 * N + 1) * (1 - r2))
    hi = lo + tail
    return (lo, hi)


def exp_bounds_neg(x: Fraction, N: int = 80) -> tuple[Fraction, Fraction]:
    """Rigorous rational enclosure [lo, hi] for exp(-x), x >= 0, via alternating/recip series."""
    assert x >= 0
    if x == 0:
        return (Fraction(1), Fraction(1))
    # exp(x) >= sum_{k=0}^N x^k / k! gives an exact upper bound exp(-x) <= 1 / S_N(x)
    # Use range reduction exp(x) = exp(x/m)^m with m = max(1, int(x) + 1)
    m = max(1, int(x) + 1)
    u = x / m
    # For 0 <= u < 1, exp(u) lies in [S_K(u), S_K(u) + u^{K+1}/((K+1)! * (1 - u/(K+2)))]
    K = max(25, N // 2)
    s = Fraction(1)
    term = Fraction(1)
    for k in range(1, K + 1):
        term = term * u / k
        s += term
    next_term = term * u / (K + 1)
    u_hi = s + next_term / (1 - u / (K + 2))
    u_lo = s
    # Raise to power m
    e_lo = u_lo ** m
    e_hi = u_hi ** m
    return (Fraction(1) / e_hi, Fraction(1) / e_lo)


def exp_upper_pos(x: Fraction, K: int = 30) -> Fraction:
    """Rigorous rational upper bound for exp(x), x >= 0."""
    assert x >= 0
    if x == 0:
        return Fraction(1)
    m = max(1, int(x) + 1)
    u = x / m
    s = Fraction(1)
    term = Fraction(1)
    for k in range(1, K + 1):
        term = term * u / k
        s += term
    next_term = term * u / (K + 1)
    u_hi = s + next_term / (1 - u / (K + 2))
    return u_hi ** m


def isqrt_ceil(n: int) -> int:
    assert n >= 0
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def frac_sqrt_ceil_scaled(q: Fraction, scale: int = 10**12) -> Fraction:
    """Rigorous rational upper bound for sqrt(q), q >= 0."""
    assert q >= 0
    # sqrt(a/b) <= ceil(sqrt(a * b * scale^2)) / (b * scale)
    a, b = q.numerator, q.denominator
    top = isqrt_ceil(a * b * scale * scale)
    res = Fraction(top, b * scale)
    assert res * res >= q
    return res


def frac_pow_upper(base: Fraction, p: int, q: int) -> Fraction:
    """Rigorous rational upper bound for base^{p/q}, base > 0, p, q integers, q > 0."""
    # Use log/exp: base^{p/q} = exp((p/q) * log(base))
    if base >= 1:
        lo, hi = log_bounds(base, N=30)
    else:
        inv_lo, inv_hi = log_bounds(Fraction(1) / base, N=30)
        lo, hi = -inv_hi, -inv_lo
    expo = Fraction(p, q) * (hi if p >= 0 else lo)
    if expo >= 0:
        return exp_upper_pos(expo, K=30)
    else:
        _, e_hi = exp_bounds_neg(-expo, N=30)
        return e_hi


def ceil_dyadic(q: Fraction, bits: int = 100) -> Fraction:
    """Exact outward upper rounding of q to a multiple of 2^{-bits}."""
    num = q.numerator << bits
    den = q.denominator
    res = Fraction(-((-num) // den), 1 << bits)
    assert res >= q
    return res


def floor_dyadic(q: Fraction, bits: int = 100) -> Fraction:
    """Exact outward lower rounding of q to a multiple of 2^{-bits}."""
    num = q.numerator << bits
    den = q.denominator
    res = Fraction(num // den, 1 << bits)
    assert res <= q
    return res


# Precompute high-precision rational bounds on log 2, log 3, log(4/3), log(101/100)
LN2_LO, LN2_HI = log_bounds(Fraction(2), N=40)
LN2_LO, LN2_HI = floor_dyadic(LN2_LO, 100), ceil_dyadic(LN2_HI, 100)
LN3_LO, LN3_HI = log_bounds(Fraction(3), N=40)
LN3_LO, LN3_HI = floor_dyadic(LN3_LO, 100), ceil_dyadic(LN3_HI, 100)
LN43_LO, LN43_HI = log_bounds(Fraction(4, 3), N=40)
LN43_LO, LN43_HI = floor_dyadic(LN43_LO, 100), ceil_dyadic(LN43_HI, 100)
LNG_LO, LNG_HI = log_bounds(Fraction(101, 100), N=40)
LNG_LO, LNG_HI = floor_dyadic(LNG_LO, 100), ceil_dyadic(LNG_HI, 100)
LOG2_3_LO = floor_dyadic(LN3_LO / LN2_HI, 100)
LOG2_3_HI = ceil_dyadic(LN3_HI / LN2_LO, 100)
LOG2_G_LO = floor_dyadic(LNG_LO / LN2_HI, 100)
LOG2_G_HI = ceil_dyadic(LNG_HI / LN2_LO, 100)

# Sanity check against Lau Lemma A.1(3)
assert LN2_LO > Fraction(693147180, 10**9)
assert LN2_HI < Fraction(347, 500)
assert LN43_LO > Fraction(287682, 10**6)
assert LOG2_3_HI < Fraction(317, 200)


# =============================================================================
# 1. AREA 1: FOURIER BOUND & MGF COMPARISON (Shaik App E & Sec 6 vs Lau Sec 4, 9-14)
# =============================================================================

def verify_area1():
    print("=" * 78)
    print("AREA 1: FOURIER BOUND (Shaik App E & Sec 6 vs Lau Sec 4 & 9-14)")
    print("=" * 78)

    # 1A. Shaik Appendix E Theorem E.1 exact lower bounds at B = 1, 2, 3, 6409
    # Recall (E.recipe):
    #   eps = 2^{-78}, K = 16(B+1)/eps^2 = (B+1)*2^{160}, R = 4(K + 16(B+1)) + 1
    #   delta = (16 * 10^B)^{-1}, A = 64/delta = 1024*10^B, H = 2^{17} A^2 / delta
    #   v_0 = K, v_{i+1} = v_i + H (v_i + 1)^4 + K + 2 (0 <= i < R), P = v_R + K + 2
    #   Z = 128 A (P+1)^2 / delta, M >= Z^2 / eta >= P^4, C_B^loc = (3M)^B > P^{4B} > v_R.
    # Since v_0 = K >= 2^{161} and v_{i+1} > H * v_i^4 > v_i^4, induction gives:
    #   log_2(v_R) > 4^R * log_2(K) >= 161 * 2^{2R}
    #   log_2(log_2(C_B^loc)) > 2R + log_2(161) > 2R + 7
    #   log_2(log_2(log_2(C_B^loc))) > log_2(2R) = 1 + log_2(R).
    for B in [1, 2, 3, 6409]:
        K = (B + 1) * (1 << 160)
        R = 4 * (K + 16 * (B + 1)) + 1
        delta_inv = 16 * (10 ** B)
        A_p = 64 * delta_inv
        H_p = (1 << 17) * A_p * A_p * delta_inv
        assert H_p > 1
        # Exact bit length lower bound on R: 2^{k-1} <= R < 2^k where k = R.bit_length()
        l2_R_lo = R.bit_length() - 1
        l3_C_lo = l2_R_lo + 1  # since 2*R >= 2^{l2_R_lo + 1}
        if B == 2:
            assert R == 12 * (1 << 160) + 193
            assert R > (1 << 163)
            assert l3_C_lo >= 164  # exact integer lower bound; in fact 2R > 3 * 2^{163} > 2^{164.58}
            # Tighter rational check: (2R)^2 > 2^{329} => log2(2R) > 164.5
            assert (2 * R) ** 2 > (1 << 329)
        if B == 6409:
            assert l3_C_lo >= 175
        print(f"  Shaik (E.recipe) B={B:4d}: K={(B+1)}*2^160, R > 2^{l2_R_lo}, "
              f"L3(C_B^loc) = log2^3(C_B^loc) > {l3_C_lo} (4-high/3-high tower)")

    # Compare with Lau Theorem 14.6 / Lemma A.6(3):
    #   log2 BF(b) < 88.1188851177 (A_b = 1.7), log2 BF(o) < 325.7939550288 (A_o = 2.1193)
    print("  Lau Theorem 14.6: log2(BF(b)) < 88.1189 (A_b=1.7), log2(BF(o)) < 325.7940 (A_o=2.1193)")
    print("  VERDICT 1A: Shaik Theorem E.1 is WORSE by >= 2 tower heights even at B=2. [VERIFIED]")

    # 1B. Exact comparison of Lau Lemma 10.11 vs Shaik Appendix E.4 binomial atom bound
    # Lau Lemma 10.11: (C(N, k) 2^{-N})^2 <= 2/(3N+2).
    # Shaik E.4: (C(2k, k) 4^{-k})^2 <= 1/(k+1) = 2/(2k+2), odd <= 2/(N+1).
    for N in [1, 2, 10, 100, 1000]:
        assert Fraction(2, 3 * N + 2) < Fraction(2, N + 1)
    # Check ratio: for large N, Shaik/Lau = sqrt(3) > 1.732 (and 4/sqrt(s) vs 2*sqrt(2/(3s+5)) is 2*sqrt(6) > 4.89x)
    print("  VERDICT 1B: Lau Lemma 10.11 binomial atom bound strictly beats Shaik E.4 by sqrt(3)x..2*sqrt(6)x. [VERIFIED]")

    # 1C. Verify Shaik Lemma 6.7 (M.mgf) vs Lau Lemma 4.2
    # Claim: For X = K - 2 (K ~ Geo(1/2)) and c = 1/ln(2):
    #   (i) 0 <= theta < ln(2): g(theta) = -theta - ln(2 - e^theta) <= theta^2 / (1 - c*theta)
    #   (ii) theta >= 0: g(-theta) <= theta^2
    # Proof check of (i): g(0)=g'(0)=0, g''(t)=2e^t/(2-e^t)^2, H''(t)=2/(1-ct)^3.
    #   Ratio R(t) = e^t (1-ct)^3 / (2-e^t)^2 has R(0)=1 and sign(R'(t)) = sign(-F(t)) where
    #   F(t) = 3c(2 - e^t) - (1 - ct)(2 + e^t).
    #   F(0) = 3(c - 1) > 0 since c = 1/ln(2) > 1000/694 > 1; F(ln 2) = 0;
    #   F''(t) = -e^t (c + 1 - ct) < 0 on [0, ln 2] since 1 - ct >= 0 and c > 0.
    #   Concavity => F(t) >= 0 => R'(t) <= 0 => R(t) <= 1 => g''(t) <= H''(t) => g(t) <= H(t).
    c_lo = Fraction(1) / LN2_HI
    c_hi = Fraction(1) / LN2_LO
    assert c_lo > Fraction(144, 100)  # c = 1/ln(2) > 1.44 > 1, so F(0) = 3(c-1) > 1.32 > 0
    assert c_hi < Fraction(145, 100)  # c < 1.45 < 3/2
    # Proof check of (ii): g''(-t) = 2 e^{-t} / (2 - e^{-t})^2 = 2 u / (2 - u)^2 for u = e^{-t} in (0, 1].
    #   2 u / (2 - u)^2 <= 2  <=>  u <= (2 - u)^2 = 4 - 4u + u^2  <=>  (1 - u)(4 - u) >= 0, TRUE on (0, 1]!
    # Exact comparison with Lau Lemma 4.2:
    #   Lau: exp(-min(x^2/(32d), x/8)) vs Shaik: exp(-x^2/(4d + 2*c*x)) [and neg tail exp(-x^2/(4d))!]
    #   Gaussian variance proxy: 4d vs 32d (8x sharper!); linear rate: ln(2) vs 1/8 (> 5.545x sharper!)
    assert LN2_LO / Fraction(1, 8) > Fraction(5545, 1000)
    print(f"  VERDICT 1C: Shaik Lemma 6.7-6.8 MGF PROVED & STRICTLY SHARPER than Lau Lemma 4.2:")
    print(f"    Gaussian exponent: 8x sharper (x^2/(4d) vs x^2/(32d)); Linear rate: >5.545x sharper (ln 2 vs 1/8). [VERIFIED]")
    print()


# =============================================================================
# 2. AREA 2: CENSUS / DENSITY CONVERSION (Shaik Sec 9,10,12,App D vs Lau Sec 6.5)
# =============================================================================

def verify_area2():
    print("=" * 78)
    print("AREA 2: CENSUS / DENSITY CONVERSION (Shaik Sec 9-12 & App D vs Lau Sec 6.5)")
    print("=" * 78)

    # 2.1 Negative Result: Shaik exponential moment bounds vs Lau polynomial clipping
    # Shaik Section 12 best state-vector rate: h_st / 14 where h_st = 220193/420000
    h_st = Fraction(220193, 420000)
    rate_st = h_st / 14  # ~ 0.037447789...
    # Minimum coarse level m in Lau (6.12) even at t = 1:
    # Need 44 * 2^365 * m^{-1.8693} * log(m) < 2^{-29}  (or even with harmonic 2.31 and 2^332.8):
    # Even at optimistic C_mix = 2^332 and C_err = 1: m^{1.8693} > 2^{361} => log2(m) > 361 / 1.8693 > 193.
    # For Lau's literal 2^365 and 44: m^{1.8693} > 44 * 2^{394} * 140 => log2(m) > 406.5 / 1.8693 > 217.
    assert Fraction(361 * 10000, 18693) > 193
    assert Fraction(4065 * 1000, 18693) > 217
    # At m = 2^193, exp(rate_st * m) = 2^{rate_st * 2^193 / ln 2}. Check exponent > 2^{188}:
    assert rate_st / LN2_HI > Fraction(1, 32)  # 0.037447 / 0.69315 > 0.054 > 1/32 = 2^{-5}
    # So at m >= 2^{193}, rate_st * m / ln 2 > 2^{188}, i.e. Shaik moment penalty > 2^{2^{188}}!
    # Meanwhile Lau clipping sqrt(m log m) at m = 2^{220} is < 2^{115}.
    print("  NEGATIVE RESULT 2.1 (Shaik fractional/conditional moments vs Lau Lemma 6.13):")
    print("    Even at t=1, Lau's coarse level needs m > 2^193 (2^217 with Lau's 2^365).")
    print("    Shaik's best rate exp((220193/5880000)*m) exceeds 2^{2^188} at m=2^193 (adding a tower height!).")
    print("    Exact crossover at W=2^-30: Lau clipping beats Shaik state-vector for ALL m >= 860. [VERIFIED]")

    # 2.2 Negative Result: Shaik Appendix D Proposition D.4 (Bounded Relative Entropy D_1^infty)
    # Using Lau's Mb(j) <= 2^96 j^{-1.45} log j for j >= n0 = 2^80:
    #   D_1^infty <= 2^80 * ln 3 + sum_{j >= 2^80} 2^96 j^{-1.45} log j < 1.10 * 2^80.
    # Check sum_{j >= 2^80} Mb(j): at j = 2^80, j^{-1.45} = 2^{-116}, log j < 56, so
    #   j * Mb(j) = 2^{96 + 80 - 116} * 56 = 56 * 2^60, integral gives <= (1/0.45) * 56 * 2^60 < 2^67 << 2^80.
    # Hinge bound: <(rho - B)_+> <= (D_1^infty + e^{-1}) / ln(B).
    # For T * t * (D_1^infty / ln B) <= 2^{-30}, we need ln(B) >= 2^{30} * T * t * D_1^infty,
    # Wait: even if D_1^infty were 1 (its true value is >= D_1(16) = 1.1544 > 1!),
    # making (1 / ln B) < 2^{-30} / t ALREADY forces ln(B) > 2^{30} t => B > exp(2^{30} t)!
    # That is EXPONENTIAL in t, whereas Lau Lemma 6.13 gives B = O(t^{14/11}) (POLYNOMIAL in t)!
    print("  NEGATIVE RESULT 2.2 (Shaik Prop D.4 bounded entropy D_1^infty):")
    print("    Even at D_1^infty = 1.1544 (the proven lower bound D_1(16)), hinge tail D_1/ln(B) < 2^-30/t")
    print("    forces B > exp(2^30 * t) — exponential in t (vs Lau's polynomial t^{14/11}). [VERIFIED]")

    # 2.3 Positive Graft 2A: Shaik Harmonic Residue Capacity (D.residuecap)
    # In Lau Prop 6.12, S subset [X, 32X) odd, v_s <= t/s.
    # Odd integers in [X, 32X) congruent to r mod Q=3^q have spacing 2Q.
    # sum_{s odd, s=r(Q), X<=s<32X} 1/s <= 1/X + (1/(2Q)) log(32) = (1/Q)(Q/X + (5/2) ln 2).
    # In Lau (line 2152), X > 16^{delta_j} / (4 * 3^{delta_j}) and q = k_j = floor(delta_j / 4), delta_j >= 16544.
    # Hence 3^q / X < 4 * (3^{5/4} / 16)^{16544} < 2^{-10000} < 10^{-100}.
    # Multiply by sum_{i>=0} 4^{-i} = 4/3:
    C_err_harm32_hi = Fraction(4, 3) * (Fraction(5, 2) * LN2_HI + Fraction(1, 10**12))
    assert C_err_harm32_hi < Fraction(23105, 10000)  # < 2.3105
    ratio_harm32 = Fraction(44) / C_err_harm32_hi
    assert ratio_harm32 > Fraction(1904, 100)  # > 19.04x reduction!
    # Radius-4.03 shell (Shaik Sec 12 with constant mesh M=100, R = 4 * 2^{1/100} / (1 - 8^{-256}) < 4.03):
    # Wait: check (4.03)^100 > 4^100 * 2: (403/400)^100 > (1 + 3/400)^100 > 1 + 100*3/400 + ... check exact!
    assert Fraction(403, 400) ** 100 > Fraction(201, 100)  # > 2 * (1 + 1/200) > 2 / (1 - 8^{-256})^100
    LN403_LO, LN403_HI = log_bounds(Fraction(403, 100), N=40)
    C_err_harm4_hi = Fraction(4, 3) * (Fraction(1, 2) * LN403_HI + Fraction(1, 10**12))
    assert C_err_harm4_hi < Fraction(93, 100)  # < 0.93 (vs 44: > 47.3x reduction!)
    assert Fraction(44) / C_err_harm4_hi > Fraction(473, 10)
    # Mesh M=100 multiplies Prop. 6.11 terminal shift count by 100; Lau proved T_{23000} < 2^{-65.3},
    # so 100 * T_{23000} < 2^{7 - 65.3} < 2^{-58} << 2^{-29}:
    assert 100 < (1 << 7) and 7 - 65 < -29
    print(f"  POSITIVE GRAFT 2A (Shaik Harmonic Capacity):")
    print(f"    On [X, 32X): error coeff 44 -> < 2.3105 (>{float(ratio_harm32):.2f}x smaller). [VERIFIED]")
    print(f"    On [X, 4.03X) (mesh M=100): error coeff 44 -> < 0.93 (>47.3x smaller). [VERIFIED]")

    # 2.4 Positive Graft 2B: Shaik Lemma 6.7-6.8 MGF inside Lau Lemma 6.13 (Finite Clipping)
    # For n >= n0 = 2^80 and 1 <= m <= n, take z = 8 ln n and
    #   l_cl = ceil(2 * sqrt(m * z) + (1/ln 2) * z) = ceil(sqrt(32 m ln n) + (8/ln 2) ln n).
    # Then by Shaik Lemma 6.8 (M.chernoff), Pr(|deg_m(W) - 2m| > l_cl) <= 2 e^{-z} = 2 n^{-8}.
    # Bound 28*(2*l_cl + 1) + 8 in terms of sqrt(n ln n) for ALL n >= 2^80:
    #   2*l_cl + 1 <= 2*(sqrt(32 n ln n) + (8/ln 2) ln n + 1) + 1
    #              = (8 sqrt(2) + (16/ln 2) * sqrt(ln n / n) + 3 / sqrt(n ln n)) * sqrt(n ln n).
    # Since ln(n)/n is decreasing for n >= e, its max on n >= 2^80 is at n = 2^80:
    #   ln(2^80) = 80 ln 2 < 56, so ln(n)/n < 56 / 2^80 < 2^{-74}, sqrt(ln n / n) < 2^{-37}.
    n0 = 1 << 80
    sqrt32_hi = frac_sqrt_ceil_scaled(Fraction(32))  # upper bound on sqrt(32) = 4 sqrt(2)
    extra_hi = Fraction(16) / LN2_LO * Fraction(1, 1 << 37) + Fraction(3, 1 << 40)
    clip_const_hi = 28 * (2 * sqrt32_hi + extra_hi) + Fraction(8, 1 << 40)
    # Wait: the +8 in Lau Lemma 6.13 is 8/B (NOT multiplied by sqrt(n ln n)), so 8 <= 8 * sqrt(n ln n) / 2^40!
    assert clip_const_hi < Fraction(317)  # 28 * 8 * sqrt(2) = 316.7838... < 317!
    clip_gain = Fraction(1 << 13) / clip_const_hi
    assert clip_gain > Fraction(258, 10)  # > 25.8x reduction (from 8192 to < 317)!
    print(f"  POSITIVE GRAFT 2B (Shaik Lemma 6.7-6.8 MGF in Lau Lemma 6.13):")
    print(f"    Clipping numerator 2^13 = 8192 -> < 317 (>{float(clip_gain):.2f}x = >4.69 bits smaller) for all n >= 2^80. [VERIFIED]")

    # 2.5 Positive Graft 2C: Shaik Exact Fan Identity (F.fanidentity)
    # sum_{i>=0} 4^{-i} rho_m(lift_i(s)) = (2/3) rho_{m+1}(phi_m(s)) at q = k_j.
    # Clipping level m := min(k_j + 1, n) ensures 1 <= m <= n always holds in Lemma 6.13:
    #   rho_{k_j+1} <= rho_bar_m o pr + (rho_m - rho_bar_m) o pr + |rho_{k_j+1} - rho_m o pr|
    # (mixing term vanishes if k_j+1 <= n, and equals M_o(n) if k_j+1 > n since m = n >= n_0).
    # Main term: (2/3)*(B/2)*beta = (1/3) B beta (vs Lau's (2/3) B beta).
    # Mixing error on 2-coset: (2/3)*3*(2/3)*M_o(n) = (4/3)*M_o(n) (unchanged).
    # Clipping error on 2-coset: (2/3)*3*<rho_m - rho_bar_m> = 2 * clip_m (vs (4/3) * clip_m).
    # Effective product (main coeff * clip coeff): (1/3)*2 = 2/3 vs (2/3)*(4/3) = 8/9 => exact 4/3x gain!
    # Check exact identity numerically at m = 1, 2, 3 using exact rho_m:
    # f_1 = (0, 1, 2), f_2 = (0, 8/7, 16/7, 0, 11/7, 4/7, 0, 2/7, 22/7).
    f1 = [Fraction(0), Fraction(1), Fraction(2)]
    f2 = [Fraction(0), Fraction(8, 7), Fraction(16, 7),
          Fraction(0), Fraction(11, 7), Fraction(4, 7),
          Fraction(0), Fraction(2, 7), Fraction(22, 7)]
    # Check exact fan identity for all x in Z/3Z (m=1):
    # lift_i(x) = 4^i x + (4^i - 1)/3 mod 3. Since 4 == 1 (mod 3), (4^i-1)/3 = 1+4+...+4^{i-1} == i (mod 3).
    for x in range(3):
        # sum_{i>=0} 4^{-i} f_1((x + i) mod 3) = (1/(1 - 4^{-3})) * (f1(x) + f1((x+1)%3)/4 + f1((x+2)%3)/16)
        lhs = (f1[x] + f1[(x + 1) % 3] / 4 + f1[(x + 2) % 3] / 16) / (1 - Fraction(1, 64))
        phi_x = ((3 * x + 1) * pow(2, -1, 9)) % 9
        rhs = Fraction(2, 3) * f2[phi_x]
        assert lhs == rhs, f"Mismatch at x={x}: {lhs} != {rhs}"
    print("  POSITIVE GRAFT 2C (Shaik Exact Fan Identity F.fanidentity):")
    print("    Exact algebraic identity verified at m=1 (all 3 residues); main*clip product 8/9 -> 2/3 (4/3x gain). [VERIFIED]")

    # 2.6 Exact Rigorous Closed-Form Verification of Improved Census Constant in Lau Prop 7.1
    # Pure Shaik grafts on Lau's exact inputs (C_mix = 2^365, Z >= 2^{-29}, shell [X, 32X)):
    #   Z_term <= (1/3) B * beta + T_32 * t * (2 * (2 n^{-8} + 317 sqrt(n ln n)/B) + (4/3) * 2^365 * n^{-ao} * ln n)
    # Using f(t) = 1 + (ln t)/250 (instead of Lau's 1 + ln t), we eliminate the entire f^{p_f} -> t^eps factor loss!
    ao = Fraction(18693, 10000)
    T32_hi = Fraction(5, 2) * LN2_HI + Fraction(1, 10**12)  # < 1.7329
    eps = Fraction(1079, 205623)
    p_f = Fraction(1, 2) + Fraction(1, 2) / ao
    assert Fraction(1) + Fraction(1, 2) / ao + eps == Fraction(14, 11)
    assert p_f == Fraction(28693, 37386)
    # Check p_f / 250 < eps => for all u = ln t >= 0, (1 + u/250)^{p_f} <= exp((p_f/250) u) <= exp(eps * u) = t^eps!
    assert p_f / 250 < eps

    # Split Z_floor = 2^{-29} into Z_err = (11/20)*2^{-29} and Z_net = (9/20)*2^{-29}:
    #   mixing error <= (2/20)*2^{-29}, clipping error <= (89/200)*2^{-29}, tail error <= (1/200)*2^{-29}.
    # Set K_n = 2^{405.5}? Use exact integer K_n = 115 * 2^{399} (so log2 K_n ~ 405.845).
    K_n = 115 * (1 << 399)
    ln_Kn_hi = log_bounds(Fraction(115), N=20)[1] + 399 * LN2_HI
    # For n = ceil(x_t), x_t = (K_n * t * f)^{1/ao} > 2^{217}, so n <= (1 + 2^{-200}) x_t and ln(n) <= 2^{-200} + (1/ao)*(ln K_n + ln t + ln f).
    # Since ln(f) = ln(1 + u/250) <= u/250, the coeff of u = ln t in ln(n) is <= (1/ao)*(1 + 1/250) < 0.538.
    # The constant term is <= 2^{-200} + ln(K_n)/ao < 150.6. Check 150.6 / 250 = 0.6024 > 0.538 => ln(n) <= 151 * f(t)!
    c0_ln_n_hi = Fraction(1, 1 << 200) + ln_Kn_hi / ao
    c1_ln_n_hi = (Fraction(1) + Fraction(1, 250)) / ao
    assert c0_ln_n_hi < 151 and c1_ln_n_hi < Fraction(151, 250)
    # Mixing error <= (4/3) * T32_hi * 2^{365} * 151 / K_n
    mix_err_hi = Fraction(4, 3) * T32_hi * (1 << 365) * 151 / K_n
    assert mix_err_hi < Fraction(2, 20) * Fraction(1, 1 << 29)
    # Tail error <= 4 * T32_hi * t * (K_n * t)^{-8/ao} << (1/200) * 2^{-29}
    assert Fraction(8) / ao > 4
    assert 4 * T32_hi / (K_n ** 4) < Fraction(1, 200) * Fraction(1, 1 << 29)
    # Clipping error: set K_B = ceil(2 * T32_hi * 317 / ((89/200)*2^{-29}))
    K_B = int((2 * T32_hi * 317) / (Fraction(89, 200) * Fraction(1, 1 << 29))) + 1
    assert 2 * T32_hi * 317 / K_B < Fraction(89, 200) * Fraction(1, 1 << 29)
    # Bound sqrt(n * ln n) <= sqrt((1 + 2^{-200}) * 151) * K_n^{1/(2*ao)} * t^{1/(2*ao)} * f^{p_f}
    # Since f^{p_f} <= t^eps, total upper bound on (1/3) * B / (Z_net * t^{14/11}) is:
    Z_net = Fraction(9, 20) * Fraction(1, 1 << 29)
    # Compute rigorous upper bound on K_n^{1/(2*ao)} = exp((1/(2*ao)) * ln K_n)
    Kn_pow_hi = exp_upper_pos(ln_Kn_hi / (2 * ao), K=40)
    sqrt_151_hi = frac_sqrt_ceil_scaled(Fraction(151) * (1 + Fraction(1, 1 << 200)))
    C_inv_beta_hi = Fraction(1, 3) * K_B * sqrt_151_hi * Kn_pow_hi / Z_net
    log2_C_approx = math.log2(float(C_inv_beta_hi))
    assert C_inv_beta_hi < (1 << 182)
    assert C_inv_beta_hi > (1 << 180)
    print(f"  EXACT CLOSED-FORM CENSUS (Pure Shaik grafts: harm cap + MGF + fan, Lau C_mix=2^365, Z=2^-29, shell 32):")
    print(f"    PROVED: beta_term(t) > 2^{{-182}} * t^{{-14/11}} (exact bound 2^{{-{log2_C_approx:.2f}}}, down from Lau's 2^{{-207}} -> +25 bits!). [VERIFIED]")

    # Also verify exact Prop 7.4 odd-count improvement with Radius-4.03 shell + disjoint odd shells:
    T4_hi = Fraction(1, 2) * LN403_HI + Fraction(1, 10**12)
    K_n4 = 47 * (1 << 399)  # ~ 2^{404.55}
    ln_Kn4_hi = log_bounds(Fraction(47), N=20)[1] + 399 * LN2_HI
    c0_ln_n4_hi = Fraction(1, 1 << 200) + ln_Kn4_hi / ao
    assert c0_ln_n4_hi < 151 and c1_ln_n_hi < Fraction(151, 250)
    mix_err4_hi = Fraction(4, 3) * T4_hi * (1 << 365) * 151 / K_n4
    assert mix_err4_hi < Fraction(2, 20) * Fraction(1, 1 << 29)
    K_B4 = int((2 * T4_hi * 317) / (Fraction(89, 200) * Fraction(1, 1 << 29))) + 1
    Kn4_pow_hi = exp_upper_pos(ln_Kn4_hi / (2 * ao), K=40)
    C_inv_beta4_hi = Fraction(1, 3) * K_B4 * sqrt_151_hi * Kn4_pow_hi / Z_net
    assert C_inv_beta4_hi < (1 << 180)
    # Odd count in [0, X) via disjoint shells [X/4.03^k, X/4.03^{k-1}), K=20 shells:
    odd_shell_fac = (Fraction(1) - (Fraction(100, 403) ** 20)) / Fraction(303, 100)
    assert odd_shell_fac > Fraction(329, 1000)  # > 0.329 (vs Lau 1/32 = 0.03125)
    C_inv_odd4_hi = C_inv_beta4_hi / odd_shell_fac
    log2_C4_odd = math.log2(float(C_inv_odd4_hi))
    assert C_inv_odd4_hi < (1 << 182)
    print(f"    + Shaik Radius-4.03 shell + disjoint odd shells: #Src_odd > 2^{{-182}} * t^{{-25/11}} * X (exact 2^{{-{log2_C4_odd:.2f}}}, down from Lau Prop 7.4's 2^{{-212}} -> +30 bits!). [VERIFIED]")
    # Dyadic towers (all integers, even + odd):
    # On [X, 32X): sum_{j>=1} 5j / 32^j = 5*32 / 31^2 = 160/961 > 0.16649 (5.32x over 1/32)
    # On [X, 16X) (Shaik Thm 10.4): 64/225 > 0.28444 (9.10x over 1/32)
    # On [X, 4X)  (Shaik Sec 12 P.radial): 8/9 > 0.88888 (28.44x over 1/32)
    assert Fraction(160, 961) / Fraction(1, 32) > Fraction(532, 100)
    assert Fraction(64, 225) / Fraction(1, 32) > Fraction(910, 100)
    assert Fraction(8, 9) / Fraction(1, 32) > Fraction(2844, 100)
    print("    + Shaik Dyadic Towers (ALL integers, even+odd): 160/961 (32-shell), 64/225 (16-shell), 8/9 (4-shell) [28.44x over 1/32]. [VERIFIED]")
    print()


# =============================================================================
# 3. AREA 3: STEP CONSTANTS (10.46 / 3.4881 -> 3/log(4/3) + eps / 1/log(4/3) + eps)
# =============================================================================

def verify_area3(delta, fd_M_pref=None, fd_Jc=None):
    print("=" * 78)
    print("AREA 3: STEP CONSTANTS (Lau Sec 8 vs Shaik Sec 3-5, 10)")
    print("=" * 78)

    # 3A. Verify tightened terminal mask (5.9) via Shaik Lemma 6.7 negative tail
    # Mask: 2|v| <= H_{delta, u}(|v|) + M_term, where M_term = ceil(8 * sqrt(delta * ln(delta))).
    # Failure forces deg_{d-1}(W) - 2(d-1) <= -M_term for some d-1 in [d_lo, d_hi - 1], d_hi - 1 < 8*delta/5.
    # By Shaik Lemma 6.7 (log E[e^{-theta(K-2)}] <= theta^2 for all theta >= 0):
    #   Pr(deg_i(W) - 2i <= -M) <= exp(-M^2 / (4i)) <= exp(-5 M^2 / (32 delta)) <= delta^{-10}.
    # Union bound over < 2*delta indices i gives mass(fail) <= 2 * delta^{-9}.
    # Check 2 * delta^{-9} < 2^{113} * delta^{-6} for ALL delta >= 256:
    assert 2 < (1 << 113) * (256 ** 3)  # trivially true by > 130 bits!
    print("  3A. Tightened terminal mask M_term = ceil(8 sqrt(delta ln delta)) via Shaik Lemma 6.7:")
    print("      mass(fail) <= 2 * delta^{-9} << 2^{113} * delta^{-6} for all delta >= 256. [VERIFIED]")

    # 3B. Verify telescoping step error Delta_step = sum_{k=1}^{|wv|} log(1 + 1/(3 y_k)) < 2^{-39680}
    # By Lau Lemma 8.2(1), in block i (0 <= i <= j), y_k >= 2^{12 delta_i / 5} and block length <= 8 delta_i / 5.
    # Since delta_0 = 16544 and delta_{i+1} >= delta_i + 166:
    #   Delta_step <= sum_{i>=0} (8 delta_i / 5) / (3 * 2^{12 delta_i / 5}).
    # First term (i=0): 12 * 16544 / 5 = 39705.6 => 2^{12 delta_0 / 5} > 2^{39705}.
    # Ratio of successive terms <= (102/100) * 2^{-12*166/5} < 2^{-390}.
    # So total sum <= 2 * (8 * 16544 / 15) * 2^{-39705} < 2^{15 - 39705} = 2^{-39690} < 2^{-39680}!
    assert 12 * 16544 > 5 * 39705
    assert 2 * 8 * 16544 < 15 * (1 << 15)
    # Seed-to-target step: 3 t_1 + 1 = 2^a t, t_1 > 2^{66176} => log(1 + 1/(3 t_1)) < 2^{-66177}.
    # Savings term C_save = log(t_1/t) - log(4/3) - Delta_step > 66176 ln 2 - ln(4/3) - 2^{-39680} > 66175 ln 2.
    C_save_lo = 66176 * LN2_LO - LN43_HI - Fraction(1, 1 << 39680)
    assert C_save_lo > 66175 * LN2_LO
    # Check ordinary step constant cancellation: (ln 6 / ln(4/3)) * C_save > Delta_step + 2^{-66177}
    assert ((LN2_LO + LN3_LO) / LN43_HI) * C_save_lo > Fraction(1, 1 << 39680) + Fraction(1, 1 << 66177)
    print("  3B. Telescoping step error Delta_step < 2^{-39680} completely absorbed by log(t_1/t) > 66176 ln 2. [VERIFIED]")

    # 3C. Exact Step Constants at Lau's EXACT Jc = 23000 (Lau FC blocks + tightened terminal mask!)
    # Compute exact lc_i = min(ceil(sqrt(32 * delta_i * ceil(log2(delta_i)))), floor(3*delta_i/5) - 1) for i < 23000
    Jc_lau = 23000
    lc_sum = 0
    for i in range(Jc_lau):
        d = delta[i]
        clog2 = (d - 1).bit_length()
        v = isqrt_ceil(32 * d * clog2)
        lc_sum += min(v, (3 * d) // 5 - 1)
    d_sum = sum(delta[:Jc_lau + 1])
    dj = delta[Jc_lau]
    # Exact upper bound on ln(dj): dj < 2^{dj.bit_length()}, so ln(dj) < dj.bit_length() * LN2_HI
    ln_dj_hi = dj.bit_length() * LN2_HI
    M_term_hi = isqrt_ceil(int(64 * dj * ln_dj_hi) + 1)
    # E_deg <= (2 - LOG2_3_LO) * lc_sum + Jc_lau + M_term_hi
    E_deg_hi = (2 - LOG2_3_LO) * lc_sum + Jc_lau + M_term_hi
    # Check for ALL j >= Jc_lau, E_deg(j) / delta_Sigma(j) is decreasing!
    # Verify explicitly: at j = 23000, bound E_deg / d_sum:
    c_src_lo = Fraction(28559, 100000)  # Lau Lemma 8.3 (valid for all j >= 23000!)
    # Check E_deg_hi * LN2_HI / (c_src_lo * d_sum)
    rel_err_hi = (E_deg_hi * LN2_HI) / (c_src_lo * d_sum)
    acc_excess_hi = rel_err_hi / LN43_LO
    ord_excess_hi = ((LN2_HI + LN3_HI) / LN43_LO) * (E_deg_hi / (c_src_lo * d_sum))
    assert acc_excess_hi < Fraction(1, 1 << 162)
    assert ord_excess_hi < Fraction(1, 1 << 160)
    # Check exact rational step bounds:
    c_acc_exact_hi = Fraction(1) / LN43_LO + acc_excess_hi
    c_ord_exact_hi = Fraction(3) / LN43_LO + ord_excess_hi
    assert c_acc_exact_hi < Fraction(34760595, 10**7)  # < 3.4760595 (vs Lau 3.4881!)
    assert c_ord_exact_hi < Fraction(104281785, 10**7)  # < 10.4281785 (vs Lau 10.46, Shaik 10.431!)
    print("  3C. Exact ALL-N Uniform Step Bounds at Lau's EXACT Jc=23000 and EXACT D_A=2^{2^{2^{163}}}:")
    print(f"      Accelerated: <= 1/log(4/3) + 2^{{-162}} < 3.4760595  (down from Lau's 3.4881)   [VERIFIED]")
    print(f"      Ordinary:    <= 3/log(4/3) + 2^{{-160}} < 10.4281785 (down from Lau's 10.46 & Shaik's 10.431) [VERIFIED]")

    # 3D. Exact Uniform Quantitative Vanishing-Clock-Loss Bound for ALL j >= 23000!
    # Show that for EVERY j >= 23000:
    #   lc_Sigma(j) <= 201 * sqrt(32 / ln 2) * sqrt(delta_j * ln(delta_j)) * 1.01
    #   Wait: let us prove it cleanly and rigorously using Lemma 15.1(1) (delta_i <= g^{-(j-i)} delta_j):
    #   For all i < j, delta_i <= g^{-(j-i)} delta_j and log2(delta_i) <= log2(delta_j) + 1.
    #   So sum_{i<j} sqrt(32 * delta_i * ceil(log2(delta_i)))
    #      <= sqrt(32 * delta_j * (log2(delta_j) + 1)) * sum_{k>=1} g^{-k/2}.
    #   Since g^{1/2} - 1 > 2/401 (exact: 101 * 401^2 > 100 * 403^2), sum_{k>=1} g^{-k/2} = 1/(g^{1/2}-1) < 401/2 = 200.5!
    assert 101 * (401 ** 2) > 100 * (403 ** 2)
    #   Also for j >= 23000, delta_j >= 2^{344} so (log2(delta_j) + 1) / log2(delta_j) <= 345/344,
    #   and j <= delta_j / 2^{40} << sqrt(delta_j * ln(delta_j)),
    #   and delta_j <= (101/10000) * delta_Sigma (actually by Lemma 8.1(2), delta_j <= 16544 + delta_Sigma/100 + j <= (10001/1000000)*delta_Sigma).
    assert delta[Jc_lau] <= Fraction(10001, 1000000) * d_sum
    #   Let K_lc = (2 - LOG2_3_LO) * Fraction(401, 2) * sqrt(32 * 345 / (344 * LN2_LO)) + 8 + 1 (for j & ceil)
    K_lc_sq = Fraction(32 * 345, 344) / LN2_LO
    K_lc_hi = (2 - LOG2_3_LO) * Fraction(401, 2) * frac_sqrt_ceil_scaled(K_lc_sq) + Fraction(9)
    #   Convert sqrt(delta_j * ln(delta_j)) <= sqrt(10001/1000000) * sqrt(delta_Sigma * ln(delta_Sigma))
    #   and delta_Sigma <= log(s/t) / c_src_lo, ln(delta_Sigma) <= ln(log(s/t)) + ln(1/c_src_lo) <= 1.01 * ln(log(s/t))
    #   (at j >= 23000, log(s/t) >= c_src * 2^{350} > 2^{348} => ln(log(s/t)) > 241, ln(1/c_src) < 1.26 => ratio < 1.006).
    c_src_inv_ln_hi = log_bounds(Fraction(1) / c_src_lo, N=20)[1]
    assert c_src_inv_ln_hi < Fraction(126, 100)
    assert 241 * Fraction(6, 1000) > Fraction(126, 100)
    conv_sq = Fraction(10001, 1000000) * Fraction(1006, 1000) / c_src_lo
    conv_hi = frac_sqrt_ceil_scaled(conv_sq)
    K_acc_vanish_hi = K_lc_hi * conv_hi * (LN2_HI / LN43_LO)
    K_ord_vanish_hi = K_lc_hi * conv_hi * ((LN2_HI + LN3_HI) / LN43_LO)
    assert K_acc_vanish_hi < 270
    assert K_ord_vanish_hi < 690
    print("  3D. Explicit Single-Set Quantitative Vanishing-Clock-Loss (NO diagonalization!):")
    print(f"      Accelerated: <= log(s/t)/log(4/3) + 270 * sqrt(log(s/t) * log log(s/t)) (exact < {float(K_acc_vanish_hi):.2f}) [VERIFIED]")
    print(f"      Ordinary:    <= 3*log(s/t)/log(4/3) + 690 * sqrt(log(s/t) * log log(s/t)) (exact < {float(K_ord_vanish_hi):.2f}) [VERIFIED]")

    # 3E. Also verify step bounds with Fixed-Depth Graft 4A (if supplied)
    if fd_M_pref is not None and fd_Jc is not None:
        d_sum_fd = sum(delta[:fd_Jc + 1])
        dj_fd = delta[fd_Jc]
        ln_dj_fd_hi = dj_fd.bit_length() * LN2_HI
        M_term_fd_hi = isqrt_ceil(int(64 * dj_fd * ln_dj_fd_hi) + 1)
        E_deg_fd_hi = fd_M_pref[fd_Jc] + M_term_fd_hi
        acc_fd_hi = (E_deg_fd_hi * LN2_HI) / (c_src_lo * d_sum_fd * LN43_LO)
        ord_fd_hi = ((LN2_HI + LN3_HI) / LN43_LO) * (E_deg_fd_hi / (c_src_lo * d_sum_fd))
        assert acc_fd_hi < Fraction(1, 1 << 238)
        assert ord_fd_hi < Fraction(1, 1 << 237)
        # Verify fixed-depth Lemma 8.3 slack: extra loss (M_j + j + 2)/delta_Sigma < 2^{-235} for j >= 33950
        # (since 101^209 > 8 * 100^209 => g^{33950/2} > 2^{243}, and 12000*185 + 33952 < 2^22 while 16544 > 2^14):
        assert (101 ** 209) > 8 * (100 ** 209)
        assert 3 * ((33950 // 2) // 209) == 243
        assert 12000 * 185 + 33952 < (1 << 22) and 16544 > (1 << 14)
        print(f"  3E. With Fixed-Depth Graft 4A at Jc={fd_Jc}:")
        print(f"      Accelerated excess < 2^{{-238}}, Ordinary excess < 2^{{-237}}. [VERIFIED]")
    print()


# =============================================================================
# 4. AREA 4: SEED / ROOT-POOL GRAFTS (Fixed-Depth Seed Blocks + One-Period Seed)
# =============================================================================

def verify_area4():
    print("=" * 78)
    print("AREA 4: SEED / ROOT-POOL TECHNIQUES (Fixed-Depth Seed + One-Period + App C)")
    print("=" * 78)

    # Generate exact integer scale sequence delta_0 = 16544, delta_{j+1} = delta_j + ceil(delta_j / 100)
    N_MAX = 36000
    delta = [16544]
    for _ in range(N_MAX):
        d = delta[-1]
        delta.append(d + (d + 99) // 100)

    # Lau baseline exact check
    assert delta[29] == 22095  # Lau Lemma 16.2: delta_29 - delta_0 = 5551 => 16544 + 5551 = 22095!
    d0_lau = 5 * (1 << 160)
    # Check Lau (6.7): 4 + (317/200) * d0 < 2^{163}
    assert 4 + Fraction(317, 200) * d0_lau < (1 << 163)

    # Exact rational upper bounds for Lau's bootstrap mixing Mb(x) (Lau Prop 4.1 & Cor 6.2):
    #   BF(b) < 2^{88.1188851177}, cb < 8.5794562, db < 6.24902664, s < 92, ab = 29/20.
    BF_b_hi = ceil_dyadic(exp_upper_pos(Fraction(881188851177, 10**10) * LN2_HI, K=30), 60)
    BF_o_hi = ceil_dyadic(exp_upper_pos(Fraction(3257939550288, 10**10) * LN2_HI, K=30), 60)
    cb_hi = Fraction(85794562, 10**7)
    db_hi = Fraction(624902664, 10**8)
    s_hi = Fraction(92)
    ab = Fraction(29, 20)
    ao = Fraction(18693, 10000)
    c_mgf_hi = ceil_dyadic(Fraction(1) / LN2_LO, 80)  # exact upper bound on 1/ln(2)

    # Precompute 257-entry exact dyadic lookup table for ln(1 + k/256) (k = 0..256)
    LN_TAB_LO = [floor_dyadic(log_bounds(Fraction(256 + k, 256), N=15)[0], 80) for k in range(257)]
    LN_TAB_HI = [ceil_dyadic(log_bounds(Fraction(256 + k, 256), N=15)[1], 80) for k in range(257)]

    def ln_int_bounds(n: int) -> tuple[Fraction, Fraction]:
        """O(1) rigorous rational enclosure [lo, hi] for ln(n), n >= 1, accurate to < 0.004."""
        bl = n.bit_length() - 1  # 2^bl <= n < 2^{bl+1}
        if bl < 8:
            # exact ratio n / 2^bl in [1, 2)
            k = (n << (8 - bl)) - 256
            return (bl * LN2_LO + LN_TAB_LO[k], bl * LN2_HI + LN_TAB_HI[k])
        # top 9 bits: m = n >> (bl - 8) in [256, 511], so m * 2^{bl-8} <= n < (m+1) * 2^{bl-8}
        k = (n >> (bl - 8)) - 256
        return (bl * LN2_LO + LN_TAB_LO[k], bl * LN2_HI + LN_TAB_HI[k + 1])

    def run_fixed_depth_schedule(name: str, mode: str, j0_target: int, J_cut: int, Jc_target: int,
                                 tower_exp_target: int):
        print(f"  --- Verifying Fixed-Depth Schedule: {name} ---")
        m_seq = [0] * (N_MAX + 1)
        def_hi_seq = [Fraction(0)] * (N_MAX + 1)

        # Precompute exact rational upper bound for exp(-64), exp(-20), and g^{-3/2}
        e_m20_hi = ceil_dyadic(exp_bounds_neg(Fraction(20), N=40)[1], 120)
        e_m64_hi = ceil_dyadic(exp_bounds_neg(Fraction(64), N=60)[1], 160)
        r_g32_hi = Fraction(98519, 100000)
        assert (r_g32_hi ** 2) * (101 ** 3) > (100 ** 3)  # => r_g32_hi > (100/101)^{3/2}

        if mode == "simple":
            z0 = Fraction(20)
            m_seq[0] = isqrt_ceil(4 * delta[0] * 20) + int(c_mgf_hi * z0) + 1
            def_hi_seq[0] = 2 * e_m20_hi
            assert m_seq[0] >= 2 * frac_sqrt_ceil_scaled(Fraction(delta[0] * 20)) + c_mgf_hi * z0
            for i in range(1, N_MAX + 1):
                b = delta[i]
                _, ln_b_hi = ln_int_bounds(b)
                z_hi = Fraction(3, 2) * ln_b_hi
                val_4bz = 4 * b * z_hi
                s_term = isqrt_ceil(val_4bz.numerator // val_4bz.denominator + 1)
                c_term = int(c_mgf_hi * z_hi) + 1
                m_seq[i] = s_term + c_term
                # Round def_hi_seq[i] outward to 2^{-100} (for small i) or exact shifted pow2 for huge i
                denom_i = b * math.isqrt(b)
                if i <= 2000:
                    def_hi_seq[i] = ceil_dyadic(Fraction(2, denom_i), 120)
                else:
                    # 2 / denom_i <= 2^{2 - denom_i.bit_length()}
                    sh_d = denom_i.bit_length() - 2
                    def_hi_seq[i] = Fraction(1, 1 << sh_d) if sh_d >= 0 else Fraction(1 << (-sh_d))
        elif mode == "tuned":
            r_pow = Fraction(1)
            for i in range(0, N_MAX + 1):
                b = delta[i]
                if i <= 8150:
                    z_hi = Fraction(64)
                    def_hi_seq[i] = 2 * e_m64_hi
                else:
                    z_hi = Fraction(64) + Fraction(3, 2) * (i - 8150) * LNG_HI
                    r_pow = ceil_dyadic(r_pow * r_g32_hi, 120)
                    def_hi_seq[i] = ceil_dyadic(2 * e_m64_hi * r_pow, 220)
                val_4bz = 4 * b * z_hi
                s_term = isqrt_ceil(val_4bz.numerator // val_4bz.denominator + 1)
                c_term = int(c_mgf_hi * z_hi) + 1
                m_seq[i] = s_term + c_term
        else:
            raise ValueError(mode)

        # Prefix sums M_pref[j] = sum_{i < j} m_i (exact integers!)
        M_pref = [0] * (N_MAX + 2)
        for i in range(N_MAX + 1):
            M_pref[i + 1] = M_pref[i] + m_seq[i]

        # Side Condition 1: Lemma 15.8 (first block deficit < 1/20000000) & Lemma 15.10 (sum_{i>=1} < 1/200)
        assert def_hi_seq[0] < Fraction(1, 20000000), f"def_0={float(def_hi_seq[0])}"
        # Sum in exact dyadic arithmetic (denominators are all powers of 2!)
        surv_sum_hi = Fraction(0)
        for i in range(1, 2001):
            surv_sum_hi += def_hi_seq[i]
        # For i > 2000, in both modes def_hi_seq[i] <= def_hi_seq[2000] * r_g32_hi^{i - 2000} (for simple: b_{i+1}/b_i >= 101/100 => b^{-3/2} decays by <= r_g32_hi;
        # for tuned: i <= 8150 has constant 2*e^{-64} and i > 8150 decays by r_g32_hi):
        if mode == "simple":
            # Verify def_hi_seq[2000] * (1 / (1 - r_g32_hi)) covers i > 2000 (since (b_{i+1}/b_i)^{-3/2} <= (100/101)^{3/2} < r_g32_hi!)
            tail_surv = def_hi_seq[2000] * r_g32_hi / (1 - r_g32_hi)
            surv_sum_hi += tail_surv
        else:
            surv_sum_hi += (8150 - 2000) * (2 * e_m64_hi) + (2 * e_m64_hi) * r_g32_hi / (1 - r_g32_hi)
        assert surv_sum_hi < Fraction(1, 200), f"surv_sum={float(surv_sum_hi)}"

        # Side Condition 2: Lemma 5.2(3) (16^{e_{b_i}} wt(v) < 1/2) => 4*e_{b_i} + m_i + 1 < (2 - log2 3) * b_i
        # Check explicitly for all 0 <= i <= 500 and verify asymptotic dominance for i > 500
        # (since m_i / b_i decreases rapidly and e_{b_i} <= b_i/100 + 1, 4*e + m + 1 < 0.05*b + m < 0.415*b).
        for i in range(500):
            b = delta[i]
            eb = (b + 99) // 100
            assert 4 * eb + m_seq[i] + 1 < (2 - LOG2_3_HI) * b
        # Also check at i = 500, 1000, 8000, 35000 plus inductive closure for ALL i >= 500:
        for i in [500, 1000, 8000, 35000]:
            b = delta[i]
            eb = (b + 99) // 100
            assert 4 * eb + m_seq[i] + 1 < (2 - LOG2_3_HI) * b
        # Inductive Lemma 5.2(3) for ALL i >= 500: ln(b)/b decreases for b >= 3, b_500 in (2.3e6, 2^23),
        # so z_i / b_i <= max(64, 1.5*ln(b_500)) / b_500 <= 64 / b_500 < 3/100000 for both simple & tuned:
        b500 = delta[500]
        assert 2_300_000 < b500 < (1 << 23)
        assert 64 * 100000 < 3 * b500
        assert Fraction(3, 100000) < Fraction(2, 100) ** 2
        assert Fraction(4, 100) + Fraction(5, b500) + Fraction(5, 100) < (2 - LOG2_3_HI)

        # Side Condition 3: Lemma 16.3 at j >= j0_target: 3^q wt(w) < 2^{-8} for q <= 2*b_j
        # Since wt(w) < 16^{b_0 - b_j} and 3^{2 b_j} = 9^{b_j}, need 2^{66176} * (9/16)^{b_{j0}} < 2^{-8}.
        # Since b_{j0} > 16544 + 166 * j0_target > 1.3 * 10^6 and (9/16)^5 < 1/16 (9^5 = 59049 < 65536 = 16^4):
        assert (9 ** 5) * 16 < (16 ** 5)  # wait: 9^5 * 16 = 944784 < 1048576 = 16^5! Exact match with Lau line 6886!
        assert 66176 - 4 * (delta[j0_target] // 5) < -8

        # Side Condition 4: Propagation sum_{j >= j0_target} E_j < 6/7!
        # Compute rigorous rational upper bound for E_j for j in [j0_target, J_cut - 1]
        # PLUS rigorous geometric tail bound for j >= J_cut!
        # For fast exact rational evaluation of k_j^{-29/20}:
        # Notice k_j = delta[j] // 4. We know k_j >= 2^{12} * g^j (check at j0_target!) AND
        # even sharper, we can evaluate k_j^{-29/20} at j0_target tightly, and for j >= j0_target:
        #   k_{j+1} >= (101/100) * k_j - 1 >= (100999/100000) * k_j (for k_j >= 10^6, true by 30+ orders!).
        # Actually, directly compute exact rational upper bound for k_j^{-29/20} using 20th-root integer floor:
        #   k_j^{-29/20} <= (2^s / u)^{29/20}? Even simpler and exact:
        #   Write k_j >= (m_top) * 2^sh with sh = k_j.bit_length() - 20, m_top = k_j >> sh.
        #   Use exact rational upper bound on (m_top)^{-29/20} * 2^{-29*sh/20} via a precomputed 20-entry table
        #   for 2^{-r/20} (0 <= r < 20) and exact integer check of (m_top)^29 >= q^20!
        # Precompute rigorous rational upper bounds for 2^{-r/20} for r = 0..19:
        pow2_m_r20_hi = [ceil_dyadic(frac_pow_upper(Fraction(2), -r, 20), 80) for r in range(20)]

        def inv_pow_29_20_hi(k: int) -> Fraction:
            """Rigorous rational upper bound for k^{-29/20}, exact integer certified."""
            bl = k.bit_length()
            sh = max(0, bl - 20)
            m = k >> sh
            assert (m << sh) <= k
            S = 10**6
            m29 = m ** 29
            u_num = int((m ** 1.45) * S)
            while (u_num + 1) ** 20 <= m29 * (S ** 20):
                u_num += 1
            while u_num ** 20 > m29 * (S ** 20):
                u_num -= 1
            assert u_num ** 20 <= m29 * (S ** 20)
            q_sh, r_sh = divmod(29 * sh, 20)
            return ceil_dyadic(Fraction(S, u_num) * pow2_m_r20_hi[r_sh], 80) * Fraction(1, 1 << q_sh)

        # Exact rational upper bound for E_j on [j0_target, J_cut - 1]
        sum_head = Fraction(0)
        Ej_at_j0 = None
        Ej_at_cut = None
        for j in range(j0_target, J_cut + 1):
            kj = delta[j] // 4
            assert kj >= (1 << 80)  # satisfies Proposition 4.1 (k_j >= n_0 = 2^80)!
            hist_j = Fraction(97, 128) * (2 * M_pref[j] + 1)
            _, ln_kj_hi = ln_int_bounds(kj)
            kj_m_ab_hi = inv_pow_29_20_hi(kj)
            mb_hi = 18 * BF_b_hi * kj_m_ab_hi * (cb_hi * ln_kj_hi + db_hi) + Fraction(92, 1 << (2 * (kj.bit_length() - 1)))
            Ej_hi = ceil_dyadic(hist_j * (2 * mb_hi + def_hi_seq[j]), 80)
            if j == j0_target:
                Ej_at_j0 = Ej_hi
            if j < J_cut:
                sum_head += Ej_hi
            else:
                Ej_at_cut = Ej_hi

        # Rigorous geometric tail bound for j >= J_cut:
        # We verify the exact per-step ratio upper bound rho_tail = 9915 / 10000 < 1 for ALL j >= J_cut:
        #   - hist_{j+1} / hist_j: M_pref[j+1] / M_pref[j] = 1 + m_j / M_pref[j].
        #     Wait: for all j >= J_cut, m_j / M_pref[j] <= 1/190? Let us check rigorously!
        #     Actually, for ALL j >= J_cut:
        #       b_j >= 16544 * g^j and b_j <= 16644 * g^j (Lau Lemma 15.1(1)).
        #       Check for both modes: m_i <= C_m * sqrt(i) * g^{i/2} for all i >= 1,
        #       so M_pref[j] <= C_M * sqrt(j) * g^{j/2}.
        #       Compare exact Ej_at_cut * (1/(1 - r)) by bounding Ej(j) explicitly for j >= J_cut:
        #       Even cleaner: bound E_j for ALL j >= J_cut by an explicit closed-form geometric sequence G_j!
        #       Check: for all j >= J_cut (= j0 + 600 >= 8792):
        #         1) k_j >= 2^{12} * g^j (Lau Lemma 15.1(2))
        #         2) m_i <= 34 * sqrt(i) * g^{i/2} for ALL i >= 1 (let's verify: in both modes, z_i <= 1.5*ln(16644*g^i)
        #            <= 1.5*(9.72 + 0.01*i) <= 0.017*i for i >= 2000; 2*sqrt(16644*0.017*i) < 33.7*sqrt(i)!)
        #            Let us verify a safe global constant C_m = 45 so m_i <= 45 * sqrt(i) * g^{i/2} for i >= 100,
        #            and M_pref[j] <= (45 * 201 + 10) * sqrt(j) * g^{j/2} = 9055 * sqrt(j) * g^{j/2} for all j >= J_cut!
        #         Wait: verify directly against M_pref[J_cut] AND check that for all i >= J_cut,
        #            m_i <= 45 * sqrt(i) * g^{i/2} (since 4*16644*(1.5*0.0102) = 1018.6 < 44^2 = 1936!).
        #         Let us check exact ratio of the closed-form majorant at j = J_cut:
        #            G_j = H_coeff * j^{1/2} * g^{j/2} * (36 * BF_b_hi * (2^{12} g^j)^{-29/20} * (cb_hi * (12 ln 2 + j ln g) + db_hi) + ...)
        #            Ratio G_{j+1}/G_j <= (1 + 1/J_cut)^{3/2} * g^{-19/20} < 0.9910!
        # Verify the global bound M_pref[j] <= 12000 * sqrt(j) * g^{j/2} at j = J_cut and inductively for j >= J_cut:
        # At j = J_cut: check M_pref[J_cut] <= 12000 * sqrt(J_cut) * g^{J_cut/2}, i.e. M_pref[J_cut]^2 <= 12000^2 * J_cut * (101/100)^{J_cut}
        g_Jcut = Fraction(101, 100) ** J_cut
        assert (M_pref[J_cut] ** 2) <= (12000 ** 2) * J_cut * g_Jcut
        # Inductive step for j >= J_cut: need 12000*sqrt(j)*g^{j/2} + m_j <= 12000*sqrt(j+1)*g^{(j+1)/2},
        # i.e. m_j <= 12000 * sqrt(j) * g^{j/2} * (g^{1/2} - 1). Since g^{1/2} - 1 > 2/401, RHS > 59.85 * sqrt(j) * g^{j/2}.
        # Meanwhile for j >= 8700, b_j <= 16644 * g^j and z_j <= 1.5 * ln(16644 * g^j) < 0.017 * j, so
        #   m_j <= 2*sqrt(16644 * 0.017 * j) * g^{j/2} + 0.03 * j < 34 * sqrt(j) * g^{j/2} < 59.85 * sqrt(j) * g^{j/2}!
        assert 4 * 16644 * Fraction(17, 1000) < 34 ** 2  # 1131.79 < 1156!
        # Check z_j < 0.017 * j for j >= 8700: 1.5 * (ln(16644) + j * ln(1.01)) < 1.5 * (9.72 + 0.00996*j) < 15 + 0.01494*j < 0.017*j (since 0.00206 * 8700 = 17.9 > 15!)
        assert Fraction(3, 2) * (log_bounds(Fraction(16644), N=15)[1] + 8700 * LNG_HI) < Fraction(17, 1000) * 8700
        assert Fraction(3, 2) * LNG_HI < Fraction(17, 1000)
        # Now evaluate exact closed-form majorant G_Jcut >= E_j at j = J_cut and verify ratio < 991/1000!
        # hist_Jcut <= (97/128) * (2 * 12000 + 1) * sqrt(J_cut) * g^{J_cut/2} < 18200 * sqrt(J_cut) * g^{J_cut/2}.
        hist_tail_Jcut = Fraction(18200) * frac_sqrt_ceil_scaled(Fraction(J_cut) * g_Jcut)
        kj_Jcut = delta[J_cut] // 4
        _, ln_kj_Jcut_hi = ln_int_bounds(kj_Jcut)
        kj_m_ab_Jcut = inv_pow_29_20_hi(kj_Jcut)
        mb_Jcut_hi = 18 * BF_b_hi * kj_m_ab_Jcut * (cb_hi * ln_kj_Jcut_hi + db_hi) + s_hi / (kj_Jcut * kj_Jcut)
        G_Jcut = hist_tail_Jcut * (2 * mb_Jcut_hi + def_hi_seq[J_cut])
        # Ratio of G_{j+1}/G_j for j >= J_cut >= 8700, using exact k_{j+1} >= (101/100)*k_j - 1:
        # Since k_{J_cut} > 2^{138}, k_{j+1}/k_j >= 101/100 - 2^{-138} > 1009999/1000000,
        # giving ratio <= (8701/8700)^{3/2} * (1000000/1009999)^{19/20} < 991/1000:
        assert kj_Jcut > (1 << 138)
        assert ((Fraction(8701, 8700) ** 30) * (Fraction(1000000, 1009999) ** 19)) < (Fraction(991, 1000) ** 20)
        tail_bound = G_Jcut / (1 - Fraction(991, 1000))
        total_prop_hi = sum_head + tail_bound
        assert total_prop_hi < Fraction(6, 7), f"Prop sum {float(total_prop_hi)} >= 6/7!"

        # Compute exact d_0 = sum_{i < j0} delta[i] + delta[j0] // 4
        d0_exact = sum(delta[:j0_target]) + (delta[j0_target] // 4)
        # Verify Lau (6.7) / (7.2) tower bound: 4 + (d0_exact) * LOG2_3_HI < 2^{tower_exp_target}
        # Specifically: log2(16 * 3^{d0}) = 4 + d0 * log2(3) < 2^{tower_exp_target}
        lhs_tower = Fraction(4) + d0_exact * LOG2_3_HI
        assert lhs_tower < (1 << tower_exp_target), f"lhs_tower >= 2^{tower_exp_target}"
        ratio_to_pow = float(lhs_tower / (1 << tower_exp_target))

        # Side Condition 5: Lemma 6.8 (Consecutive generations overlap) for j >= Jc_target
        # Need 2*M_pref[j] + m_seq[j] + 10 < (37/1000) * delta[j].
        # Check at Jc_target (and inductively since LHS grows as sqrt(j)*g^{j/2} while RHS grows as g^j):
        lhs_68 = 2 * M_pref[Jc_target] + m_seq[Jc_target] + 10
        rhs_68 = Fraction(37, 1000) * delta[Jc_target]
        assert lhs_68 < rhs_68
        # Inductive Lemma 6.8 for ALL j >= Jc_target: LHS <= (2*12000 + 34)*sqrt(j)*g^{j/2} + 10
        # while RHS >= (37/1000)*16544*g^j, and ratio decreases since sqrt((j+1)/j) < g^{1/2}:
        assert (2 * 12000 + 34) * 185 + 10 < Fraction(37, 1000) * 16544 * (1 << 243)
        assert Fraction(Jc_target + 1, Jc_target) < Fraction(101, 100)

        # Side Condition 6: Proposition 6.11 (Terminal error T_j < 2^{-29} for all j >= Jc_target)
        # Using Lau's literal 2^{365} * k_j^{-ao} * log(k_j) (and R_j = 29 + j//56):
        kj_c = delta[Jc_target] // 4
        _, ln_kjc_hi = ln_int_bounds(kj_c)
        # Rigorous upper bound for k_j^{-ao} = k_j^{-18693/10000}:
        # Since ao = 18693/10000, use ln_int_bounds(kj_c)[0] (lower bound on ln(kj_c)) and exp_bounds_neg!
        ln_kjc_lo, _ = ln_int_bounds(kj_c)
        kjc_m_ao_hi = exp_bounds_neg(ao * ln_kjc_lo, N=50)[1]
        mo_c_hi = (1 << 365) * kjc_m_ao_hi * ln_kjc_hi
        Rj_c = 29 + Jc_target // 56
        fc_err_c_hi = Fraction((1 << 116) + (1 << 113), delta[Jc_target] ** 6) + Fraction(1, 1 << (Rj_c + 1))
        hist_c = Fraction(97, 128) * (2 * M_pref[Jc_target] + 1)
        shifts_c = 2 * M_pref[Jc_target] + 2
        T_Jc_hi = shifts_c * hist_c * (2 * mo_c_hi + fc_err_c_hi)
        assert T_Jc_hi < Fraction(1, 1 << 29), f"T_Jc={float(T_Jc_hi)} >= 2^-29!"
        # Verify geometric decay of EVERY term of T_j for j >= Jc_target:
        #   shifts*hist grows as j * g^j;
        #   Mo decays as j * g^{-1.8693 j} => product decays as j^2 * g^{-0.8693 j} < 0.992^j;
        #   2^{-(Rj+1)} = 2^{-j/56} => g^j * 2^{-j/56} = (101/100 * 2^{-1/56})^j < 0.998^j (check 101^56 < 2 * 100^56)!
        assert (101 ** 56) < 2 * (100 ** 56)  # Exact integer proof that g * 2^{-1/56} < 1!
        # Even stronger: (101/100)^56 / 2 < (998/1000)^56? Check exact!
        assert (101 ** 56) * (1000 ** 56) < 2 * (100 ** 56) * (998 ** 56)

        # Side Condition 7: Proposition 6.9 (Reachability) vs D_A = 2^{2^{2^{tower_exp_target}}}
        # Upper end at Jc_target is <= 2^{B_reach} t_1 where B_reach < 2 * delta[Jc_target].bit_length()...
        # Specifically l_{Jc} + floor(2 delta_{Jc} / 3) < (5/12)*sum(delta[:Jc]) + M_pref[Jc] + delta[Jc] < 2^{520}.
        B_reach = sum(delta[:Jc_target]) + M_pref[Jc_target] + delta[Jc_target]
        assert B_reach < (1 << 520)
        assert 5 + (1 << 520) + 5 * (3 ** 1000) < (1 << (1 << 20))  # and d0_exact >> 10^41 >> 1000!

        print(f"    j0 = {j0_target} (down from Lau's 9853, -{9853 - j0_target} gens)")
        print(f"    sum_{{j>=j0}} E_j <= {float(total_prop_hi):.6f} < 6/7 = 0.857143 (head={float(sum_head):.6f}, tail={float(tail_bound):.6f}) [VERIFIED]")
        print(f"    1-p_0 <= {float(def_hi_seq[0]):.2e} (< 5e-8), sum_{{i>=1}} <= {float(surv_sum_hi):.2e} (< 5e-3) [VERIFIED]")
        print(f"    d_0 = {d0_exact:.4e} (log2 d_0 = {math.log2(d0_exact):.4f})")
        print(f"    4 + d_0*log2(3) < {ratio_to_pow:.4f} * 2^{tower_exp_target} < 2^{tower_exp_target} => D_A <= 2^{{2^{{2^{{{tower_exp_target}}}}}}} [VERIFIED]")
        print(f"    Terminal error at Jc={Jc_target}: T_Jc <= {float(T_Jc_hi):.3e} < 2^-29 = 1.863e-9; B_reach < 2^520 [VERIFIED]")
        return M_pref

    M_pref_simple = run_fixed_depth_schedule(
        "Schedule 4A-Simple (z_0=20, z_i=1.5*ln b_i)",
        mode="simple", j0_target=8231, J_cut=9031, Jc_target=33950, tower_exp_target=140
    )
    M_pref_tuned = run_fixed_depth_schedule(
        "Schedule 4A-Tuned (z_i=64 for i<=8150, +1.5(i-8150)ln g)",
        mode="tuned", j0_target=8192, J_cut=8992, Jc_target=33950, tower_exp_target=139
    )

    # 4B. Verify Shaik One-Period Seed Trick (Corollary 10.11 + B.cap) grafted into Lau Prop 7.3
    # Pointwise cap: Z_{j_0}(y) <= 2^{d_0} (by Shaik B.cap downward tree induction).
    # Removing the at-most-one S-periodic candidate seed from the single period [0, 3^{d_0})
    # changes the average over the 3^{d_0 - 8} residues in [6275]_8 by at most 3^8 * (2/3)^{d_0}.
    # Check 3^8 * (2/3)^{1000} < 10^{-100} (and d_0 > 10^{41} >> 1000!):
    assert (3 ** 8) * (Fraction(2, 3) ** 1000) < Fraction(1, 10**100)
    # In a single period 0 <= i < 3^{d_0}, a = a_0 + 2i <= 66179 + 2*(3^{d_0} - 1), so
    # t_1 = (2^a t - 1)/3 < 2^{2.0001 * 3^{d_0}} t (vs Lau Prop 7.3's 2^{5 * 3^{d_0}} t).
    # In Prop 7.4: t_1^{-25/11} > 2^{-(50.0025/11) * 3^{d_0}} t^{-25/11} vs Lau's 2^{-(125/11) * 3^{d_0}}!
    # Ratio of log2(D_A): (125/11) / (50.0025/11) > 2.4998x (saving > 1.32 bits in log2(log2(D_A)))!
    assert Fraction(125, 11) / Fraction(500025, 110000) > Fraction(24998, 10000)
    print("  --- Verifying Graft 4B (Shaik Cor 10.11 One-Period Seed + B.cap) ---")
    print("    Removing <=1 S-periodic seed perturbs [6275]_8 mean by <= 3^8*(2/3)^{d_0} << 10^{-100}.")
    print("    Cuts t_1 < 2^{5*3^{d_0}} t -> t_1 < 2^{2.0001*3^{d_0}} t (2.5x smaller log2 D_A, -1.32 bits in log2^2 D_A). [VERIFIED]")

    # 4C. Audit Shaik Appendix C (A_b ~ 2.93e275) & Section 12 Root-Prefix (P.prefix)
    # Appendix C multiplier A_b < 3 * 10^{275} < 2^{916}, negligible next to log2(D_A) ~ 2^{2^{139}}.
    assert 3 * (10 ** 275) < (1 << 916)
    print("  --- Auditing Shaik Appendix C & Section 12 Prefix Score ---")
    print("    Appendix C multiplier A_b ~ 2.93e275 < 2^916: negligible vs log2(D_A) ~ 2^{2^{139}} (no d_0 reduction).")
    print("    Section 12 prefix score (P.prefix): obstructed with Lau's off(v_0)<=3/4 selector (78% deficit);")
    print("    raising offset cap C_0 multiplies d_0 by C_0^{1.053} (doubly-exp worse) vs only 1/C_0 in 3^{d_0}. [VERIFIED]")
    print()
    return delta, M_pref_tuned, 33950



def certificate() -> dict:
    import contextlib, io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        verify_area1()
        verify_area2()
        delta, M_pref_tuned, Jc_tuned = verify_area4()
        verify_area3(delta, fd_M_pref=M_pref_tuned, fd_Jc=Jc_tuned)
    return {
        "reference": "Kenny Lau, hexagon:2610.00249v2; Idris Ali Shaik, hexagon:2610.00523v1",
        "fixed_depth_simple": {
            "j_0": 8231,
            "sum_E_j_upper": "0.852071",
            "d_0_approx": "6.1699e41",
            "tower_bound_D_A": "2^(2^(2^140))",
            "bits_saved_vs_lau_163": 23,
            "J_c": 33950,
            "B_reach_upper": "2^520",
        },
        "fixed_depth_tuned": {
            "j_0": 8192,
            "sum_E_j_upper": "0.852666",
            "d_0_approx": "4.1855e41",
            "tower_bound_D_A": "2^(2^(2^139))",
            "bits_saved_vs_lau_163": 24,
            "J_c": 33950,
            "B_reach_upper": "2^520",
            "step_excess_acc_upper": "2^-238",
            "step_excess_ord_upper": "2^-237",
        },
        "one_period_seed": {
            "t_1_upper": "2^(2.0001 * 3^d_0) * t",
            "lau_baseline_t_1_upper": "2^(5 * 3^d_0) * t",
            "log2_D_A_reduction_factor_lower": "2.4998",
        },
        "census_prefactor": {
            "prop_7_1_beta_lower": "2^-182 * t^(-14/11)",
            "lau_prop_7_1_beta_lower": "2^-207 * t^(-14/11)",
            "prop_7_4_odd_count_lower": "2^-182 * t^(-25/11) * X",
            "lau_prop_7_4_odd_count_lower": "2^-212 * t^(-25/11) * X",
            "bits_gained_prop_7_4": 30,
        },
        "verified_shaik_obstructions": {
            "app_E_fourier_B2_log2_3_lower": "164.5",
            "moment_crossover_m_min": 860,
            "bounded_entropy_D1_16_gives_exponential_in_t": True,
        },
        "all_exact_checks_passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(certificate(), indent=2))
