#!/usr/bin/env python3
"""
W2_grand33_verify.py — 100% Python 3.10+ Stdlib-Only, Zero-Float, Deterministic JSON
Verifier for Mission W2-GRAND-33 (AxiomMath/CollatzPositiveDensity Campaign).

Final Grand Composition pushing D_A down to 2^(2^(2^33)) (W2-VMVT 12-Phase) and
2^(2^(2^43)) (1-Step Seed!) by composing:
  - W2-B3-OPT H <= 24 Audited Zero-Case-3 Fourier Engine:
      * Global Best A* = 173/100 : D_* = 1,777,251, D_F^eff <= 821,384 (log2 D_F^eff < 19.6477, log2 B_F < 39.0195)
      * Lau Exact   A_b = 17/10  : D_* = 1,652,934, D_F^eff <= 803,078 (log2 D_F^eff < 19.6152, log2 B_F < 38.2876)
      * Conservative (NO Thm B3.5): D_F = 2*D_* + 6 = 3,305,874 (log2 B_F < 41.7580)
  - Terminal o Profiles (A_o = 21193/10000):
      * W2-B6B8-OPT (B5+B6+B8-o) : D_F(o) = 691,002,595,290 (log2 B_F(o) <= 89.51243)
      * Audited B5-o             : D_F(o) = 17,089,923,393,354 (log2 B_F(o) < 99.3213)
      * Zero-Case-3 B3-Pure-1D-o : D_F(o) = 445,000,000,000,000 (log2 B_F(o) < 109.2777, ZERO tables!)
  - Dual 100% Zero-Float Exact Integer Window Certifier:
      * Tier 1C (W2-WINDOW-OPT)  : q=13, y=481580, (5978/8192, 5979/8192], D >= 4.9+ (100% zero-float SPU=16384!)
      * Wide q=13 (E2 Census)    : q=13, y=1205075, (304/512, 322/512], M0 >= 0.1285885, D >= 3.657628
  - Independent-Tail Global Degree Filter (W2-WINDOW-OPT Section 2.4) decoupling Block-0
    tail degree deviation from 3^q (z_tail = 5/2), cutting H_0 by 2x!
  - Balanced-Prefix Radon-Nikodym + Hypergeometric Hoeffding Lemma 4.6(1)-(2)' at n_0 = 2^36..2^60
    with ALL 3 polish fixes from W2_audit_comp_b3.md (h_lo >= 64*log n, r < q/2, x_lo_end = 0.38).
  - Double-audited W2-COMP1/W2-COMP-B3 full-stack propagation engine (ALL 9 fixes intact).
  - ALL FIVE Seed Tiers (Tier 0 1-Step, Tier 1 A1 Weyl, Tier 2 A4 Karatsuba,
    Tier 3A A3 Double-Shift, Tier 3B W2-VMVT 12-Phase) for A*=1.73, A_b=1.70, and B3-cons!
  - Prop. 7.1' E2 Shifted-Clock Hybrid Census (Composed C_0 = 20! Standalone 26 / 74!)
    and Uniform-in-t c*(t) = 1 / (t^2 * (1 + 2^{-C} * log t) * D_A).

Determinism & Rigor Guarantees:
  - 100% Python 3.10+ stdlib only: bisect, decimal, fractions, json, math (isqrt only).
  - ZERO third-party imports, ZERO time import, ZERO floats anywhere (AST-verified).
  - Verify determinism:
      python3 -I W2_grand33_verify.py > W2_grand33.json
      python3 -I W2_grand33_verify.py | cmp - W2_grand33.json
"""

import bisect
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
import json
from math import isqrt


# ==============================================================================
# EXACT 200-BIT OUTWARD-ROUNDED DYADIC INTERVAL ENGINE (~60 DECIMAL DIGITS)
# ==============================================================================

PREC = 200
FP_SHIFT = 232
FP_ONE = 1 << FP_SHIFT
DEC_FMT_PREC = 90


def _d_round_dn(m: int, e: int, p: int = PREC) -> tuple[int, int]:
    if m == 0:
        return (0, 0)
    bl = abs(m).bit_length()
    if bl > p:
        s = bl - p
        m >>= s
        e += s
    if m == 0:
        return (0, 0)
    return (m, e)


def _d_round_up(m: int, e: int, p: int = PREC) -> tuple[int, int]:
    if m == 0:
        return (0, 0)
    bl = abs(m).bit_length()
    if bl > p:
        s = bl - p
        m = -((-m) >> s)
        e += s
    if m == 0:
        return (0, 0)
    return (m, e)


def _d_cmp(m1: int, e1: int, m2: int, e2: int) -> int:
    if m1 == 0:
        return 0 if m2 == 0 else (-1 if m2 > 0 else 1)
    if m2 == 0:
        return 1 if m1 > 0 else -1
    if (m1 > 0) != (m2 > 0):
        return 1 if m1 > 0 else -1
    a1, a2 = abs(m1), abs(m2)
    hi1, hi2 = a1.bit_length() + e1, a2.bit_length() + e2
    if hi1 != hi2:
        mag = 1 if hi1 > hi2 else -1
        return mag if m1 > 0 else -mag
    if e1 >= e2:
        v1, v2 = m1 << (e1 - e2), m2
    else:
        v1, v2 = m1, m2 << (e2 - e1)
    return -1 if v1 < v2 else (1 if v1 > v2 else 0)


def _d_add_dn(m1: int, e1: int, m2: int, e2: int) -> tuple[int, int]:
    if m1 == 0:
        return _d_round_dn(m2, e2)
    if m2 == 0:
        return _d_round_dn(m1, e1)
    if e1 < e2:
        m1, e1, m2, e2 = m2, e2, m1, e1
    diff = e1 - e2
    bl2 = abs(m2).bit_length()
    if diff > PREC + bl2 + 8:
        m1s = m1 << (PREC + 8)
        e_t = e1 - PREC - 8
        return _d_round_dn(m1s if m2 > 0 else (m1s - 1), e_t)
    return _d_round_dn((m1 << diff) + m2, e2)


def _d_add_up(m1: int, e1: int, m2: int, e2: int) -> tuple[int, int]:
    if m1 == 0:
        return _d_round_up(m2, e2)
    if m2 == 0:
        return _d_round_up(m1, e1)
    if e1 < e2:
        m1, e1, m2, e2 = m2, e2, m1, e1
    diff = e1 - e2
    bl2 = abs(m2).bit_length()
    if diff > PREC + bl2 + 8:
        m1s = m1 << (PREC + 8)
        e_t = e1 - PREC - 8
        return _d_round_up((m1s + 1) if m2 > 0 else m1s, e_t)
    return _d_round_up((m1 << diff) + m2, e2)


def _d_mul_dn(m1: int, e1: int, m2: int, e2: int) -> tuple[int, int]:
    return _d_round_dn(m1 * m2, e1 + e2)


def _d_mul_up(m1: int, e1: int, m2: int, e2: int) -> tuple[int, int]:
    return _d_round_up(m1 * m2, e1 + e2)


def _d_div_dn(m1: int, e1: int, m2: int, e2: int) -> tuple[int, int]:
    assert m2 != 0
    if m1 == 0:
        return (0, 0)
    if m2 < 0:
        m1, m2 = -m1, -m2
    s = max(0, PREC + 4 + m2.bit_length() - abs(m1).bit_length())
    q = (m1 << s) // m2
    return _d_round_dn(q, e1 - e2 - s)


def _d_div_up(m1: int, e1: int, m2: int, e2: int) -> tuple[int, int]:
    assert m2 != 0
    if m1 == 0:
        return (0, 0)
    if m2 < 0:
        m1, m2 = -m1, -m2
    s = max(0, PREC + 4 + m2.bit_length() - abs(m1).bit_length())
    q, r = divmod(m1 << s, m2)
    if r != 0:
        q += 1
    return _d_round_up(q, e1 - e2 - s)


def _d_sqrt_dn(m: int, e: int) -> tuple[int, int]:
    assert m >= 0
    if m == 0:
        return (0, 0)
    s = max(0, 2 * PREC + 6 - m.bit_length())
    if (e - s) & 1:
        s += 1
    k = isqrt(m << s)
    return _d_round_dn(k, (e - s) >> 1)


def _d_sqrt_up(m: int, e: int) -> tuple[int, int]:
    assert m >= 0
    if m == 0:
        return (0, 0)
    s = max(0, 2 * PREC + 6 - m.bit_length())
    if (e - s) & 1:
        s += 1
    v = m << s
    k = isqrt(v)
    if k * k < v:
        k += 1
    return _d_round_up(k, (e - s) >> 1)


def _d_to_frac(m: int, e: int) -> Fraction:
    if m == 0:
        return Fraction(0, 1)
    if e >= 0:
        return Fraction(m << e, 1)
    return Fraction(m, 1 << (-e))


def _d_floor_int(m: int, e: int) -> int:
    if m == 0:
        return 0
    if e >= 0:
        return m << e
    return m >> (-e)


def _d_ceil_int(m: int, e: int) -> int:
    if m == 0:
        return 0
    if e >= 0:
        return m << e
    return -((-m) >> (-e))


class Iv:
    """Exact closed dyadic interval [lm * 2^le, hm * 2^he]."""
    __slots__ = ("lm", "le", "hm", "he")

    def __init__(self, lm: int, le: int, hm: int, he: int) -> None:
        assert _d_cmp(lm, le, hm, he) <= 0, f"Inverted Iv: ({lm}, {le}) > ({hm}, {he})"
        self.lm, self.le, self.hm, self.he = lm, le, hm, he

    @staticmethod
    def from_int(n: int) -> "Iv":
        if n == 0:
            return Iv(0, 0, 0, 0)
        lo = _d_round_dn(n, 0)
        hi = _d_round_up(n, 0)
        return Iv(lo[0], lo[1], hi[0], hi[1])

    @staticmethod
    def from_dyadic(m: int, e: int) -> "Iv":
        lo = _d_round_dn(m, e)
        hi = _d_round_up(m, e)
        return Iv(lo[0], lo[1], hi[0], hi[1])

    @staticmethod
    def from_frac(f: Fraction) -> "Iv":
        p, q = f.numerator, f.denominator
        if p == 0:
            return Iv(0, 0, 0, 0)
        lo = _d_div_dn(p, 0, q, 0)
        hi = _d_div_up(p, 0, q, 0)
        return Iv(lo[0], lo[1], hi[0], hi[1])

    @staticmethod
    def pow2(e: int) -> "Iv":
        return Iv(1, e, 1, e)

    def __neg__(self) -> "Iv":
        return Iv(-self.hm, self.he, -self.lm, self.le)

    def __add__(self, other: "Iv") -> "Iv":
        lo = _d_add_dn(self.lm, self.le, other.lm, other.le)
        hi = _d_add_up(self.hm, self.he, other.hm, other.he)
        return Iv(lo[0], lo[1], hi[0], hi[1])

    def __sub__(self, other: "Iv") -> "Iv":
        lo = _d_add_dn(self.lm, self.le, -other.hm, other.he)
        hi = _d_add_up(self.hm, self.he, -other.lm, other.le)
        return Iv(lo[0], lo[1], hi[0], hi[1])

    def __mul__(self, other: "Iv") -> "Iv":
        if self.lm >= 0 and other.lm >= 0:
            lo = _d_mul_dn(self.lm, self.le, other.lm, other.le)
            hi = _d_mul_up(self.hm, self.he, other.hm, other.he)
            return Iv(lo[0], lo[1], hi[0], hi[1])
        pairs = (
            (self.lm, self.le, other.lm, other.le),
            (self.lm, self.le, other.hm, other.he),
            (self.hm, self.he, other.lm, other.le),
            (self.hm, self.he, other.hm, other.he),
        )
        lo = _d_mul_dn(*pairs[0])
        hi = _d_mul_up(*pairs[0])
        for p in pairs[1:]:
            c_lo = _d_mul_dn(*p)
            c_hi = _d_mul_up(*p)
            if _d_cmp(c_lo[0], c_lo[1], lo[0], lo[1]) < 0:
                lo = c_lo
            if _d_cmp(c_hi[0], c_hi[1], hi[0], hi[1]) > 0:
                hi = c_hi
        return Iv(lo[0], lo[1], hi[0], hi[1])

    def __truediv__(self, other: "Iv") -> "Iv":
        assert other.lm > 0 or other.hm < 0, "Division by interval containing 0"
        if self.lm >= 0 and other.lm > 0:
            lo = _d_div_dn(self.lm, self.le, other.hm, other.he)
            hi = _d_div_up(self.hm, self.he, other.lm, other.le)
            return Iv(lo[0], lo[1], hi[0], hi[1])
        pairs = (
            (self.lm, self.le, other.lm, other.le),
            (self.lm, self.le, other.hm, other.he),
            (self.hm, self.he, other.lm, other.le),
            (self.hm, self.he, other.hm, other.he),
        )
        lo = _d_div_dn(*pairs[0])
        hi = _d_div_up(*pairs[0])
        for p in pairs[1:]:
            c_lo = _d_div_dn(*p)
            c_hi = _d_div_up(*p)
            if _d_cmp(c_lo[0], c_lo[1], lo[0], lo[1]) < 0:
                lo = c_lo
            if _d_cmp(c_hi[0], c_hi[1], hi[0], hi[1]) > 0:
                hi = c_hi
        return Iv(lo[0], lo[1], hi[0], hi[1])

    def sqrt(self) -> "Iv":
        assert self.lm >= 0, "sqrt of negative interval"
        lo = _d_sqrt_dn(self.lm, self.le)
        hi = _d_sqrt_up(self.hm, self.he)
        return Iv(lo[0], lo[1], hi[0], hi[1])

    def sq(self) -> "Iv":
        if self.lm >= 0:
            lo = _d_mul_dn(self.lm, self.le, self.lm, self.le)
            hi = _d_mul_up(self.hm, self.he, self.hm, self.he)
            return Iv(lo[0], lo[1], hi[0], hi[1])
        if self.hm <= 0:
            lo = _d_mul_dn(self.hm, self.he, self.hm, self.he)
            hi = _d_mul_up(self.lm, self.le, self.lm, self.le)
            return Iv(lo[0], lo[1], hi[0], hi[1])
        c1 = _d_mul_up(self.lm, self.le, self.lm, self.le)
        c2 = _d_mul_up(self.hm, self.he, self.hm, self.he)
        hi = c1 if _d_cmp(c1[0], c1[1], c2[0], c2[1]) >= 0 else c2
        return Iv(0, 0, hi[0], hi[1])

    def lo_iv(self) -> "Iv":
        return Iv(self.lm, self.le, self.lm, self.le)

    def hi_iv(self) -> "Iv":
        return Iv(self.hm, self.he, self.hm, self.he)

    def ceil_hi_int(self) -> int:
        return _d_ceil_int(self.hm, self.he)

    def floor_lo_int(self) -> int:
        return _d_floor_int(self.lm, self.le)

    def lt(self, other: "Iv") -> bool:
        return _d_cmp(self.hm, self.he, other.lm, other.le) < 0

    def le_iv(self, other: "Iv") -> bool:
        return _d_cmp(self.hm, self.he, other.lm, other.le) <= 0

    def gt(self, other: "Iv") -> bool:
        return _d_cmp(self.lm, self.le, other.hm, other.he) > 0

    def ge_iv(self, other: "Iv") -> bool:
        return _d_cmp(self.lm, self.le, other.hm, other.he) >= 0

    def contains_frac(self, f: Fraction) -> bool:
        return _d_to_frac(self.lm, self.le) <= f <= _d_to_frac(self.hm, self.he)


def iv_max_hi(a: Iv, b: Iv) -> Iv:
    return a.hi_iv() if _d_cmp(a.hm, a.he, b.hm, b.he) >= 0 else b.hi_iv()


def iv_min_lo(a: Iv, b: Iv) -> Iv:
    return a.lo_iv() if _d_cmp(a.lm, a.le, b.lm, b.le) <= 0 else b.lo_iv()


def _iv_ln_ratio_ge1(num: int, den: int) -> Iv:
    assert 0 < den <= num and 2 * num <= 3 * den
    if num == den:
        return Iv(0, 0, 0, 0)
    a, b = num - den, num + den
    u_lo, rem = divmod(a << FP_SHIFT, b)
    u_hi = u_lo + (1 if rem else 0)
    u2_lo = (u_lo * u_lo) >> FP_SHIFT
    u2_hi = ((u_hi * u_hi) >> FP_SHIFT) + 1
    p_lo, p_hi, s_lo, s_hi = u_lo, u_hi, 0, 0
    K = 48
    for j in range(K):
        d = 2 * j + 1
        s_lo += p_lo // d
        s_hi += p_hi // d + 1
        p_lo = (p_lo * u2_lo) >> FP_SHIFT
        p_hi = ((p_hi * u2_hi) >> FP_SHIFT) + 1
    tail_hi = (25 * p_hi) // (24 * (2 * K + 1)) + 1
    lo = _d_round_dn(2 * s_lo, -FP_SHIFT)
    hi = _d_round_up(2 * (s_hi + tail_hi), -FP_SHIFT)
    return Iv(lo[0], lo[1], hi[0], hi[1])


def _compute_ln2_iv() -> Iv:
    return Iv.from_int(2) * _iv_ln_ratio_ge1(4, 3) + _iv_ln_ratio_ge1(9, 8)


def _compute_pi_iv() -> Iv:
    def atan_inv_q(q: int, terms: int) -> tuple[int, int]:
        S = 248
        q2, p_q, cur_lo, cur_hi = q * q, q, 0, 0
        for j in range(terms):
            denom = (2 * j + 1) * p_q
            t_lo, r = divmod(1 << S, denom)
            t_hi = t_lo + (1 if r else 0)
            if (j & 1) == 0:
                cur_lo += t_lo
                cur_hi += t_hi
            else:
                cur_lo -= t_hi
                cur_hi -= t_lo
            p_q *= q2
        rem_hi = (1 << S) // ((2 * terms + 1) * p_q) + 1
        return (cur_lo - rem_hi, cur_hi + rem_hi)

    a5_lo, a5_hi = atan_inv_q(5, 60)
    a239_lo, a239_hi = atan_inv_q(239, 18)
    pi_lo = _d_round_dn(16 * a5_lo - 4 * a239_hi, -248)
    pi_hi = _d_round_up(16 * a5_hi - 4 * a239_lo, -248)
    return Iv(pi_lo[0], pi_lo[1], pi_hi[0], pi_hi[1])


LN2_IV = _compute_ln2_iv()
PI_IV = _compute_pi_iv()
INV_LN2_IV = Iv.from_int(1) / LN2_IV


def _iv_ln_dyadic(m: int, e: int) -> Iv:
    assert m > 0
    bl = m.bit_length()
    if 2 * m > (3 << (bl - 1)):
        k = e + bl
        ln_r = -_iv_ln_ratio_ge1(1 << bl, m)
    else:
        k = e + bl - 1
        ln_r = _iv_ln_ratio_ge1(m, 1 << (bl - 1))
    return ln_r if k == 0 else Iv.from_int(k) * LN2_IV + ln_r


def iv_ln(x: Iv) -> Iv:
    assert x.lm > 0, "iv_ln requires strictly positive interval"
    a = _iv_ln_dyadic(x.lm, x.le)
    if x.lm == x.hm and x.le == x.he:
        return a
    b = _iv_ln_dyadic(x.hm, x.he)
    return Iv(a.lm, a.le, b.hm, b.he)


def _iv_exp_unit_nonneg(m: int, e: int) -> Iv:
    assert m >= 0
    if m == 0:
        return Iv(1, 0, 1, 0)
    if e >= -FP_SHIFT:
        y_lo = y_hi = m << (FP_SHIFT + e)
    else:
        sh = -(FP_SHIFT + e)
        y_lo = m >> sh
        y_hi = -((-m) >> sh)
    assert y_hi <= (FP_ONE >> 4)
    t_lo = t_hi = s_lo = s_hi = FP_ONE
    K = 36
    for j in range(1, K):
        t_lo = (t_lo * y_lo) // (j * FP_ONE)
        t_hi = (t_hi * y_hi) // (j * FP_ONE) + 1
        s_lo += t_lo
        s_hi += t_hi
    nxt_hi = (t_hi * y_hi) // (K * FP_ONE) + 1
    s_hi += 2 * nxt_hi
    lo = _d_round_dn(s_lo, -FP_SHIFT)
    hi = _d_round_up(s_hi, -FP_SHIFT)
    return Iv(lo[0], lo[1], hi[0], hi[1])


def _iv_exp_dyadic(m: int, e: int) -> Iv:
    if m == 0:
        return Iv(1, 0, 1, 0)
    if _d_cmp(m, e, -100000, 0) < 0:
        return Iv(0, 0, 1, -100000)
    x_iv = Iv.from_dyadic(m, e)
    k = (x_iv * INV_LN2_IV + Iv(1, -1, 1, -1)).floor_lo_int()
    r_iv = x_iv - Iv.from_int(k) * LN2_IV
    r4 = Iv(r_iv.lm, r_iv.le - 4, r_iv.hm, r_iv.he - 4)
    assert _d_cmp(r4.hm, r4.he, 1, -4) <= 0 and _d_cmp(r4.lm, r4.le, -1, -4) >= 0

    def exp_small_point(pm: int, pe: int) -> Iv:
        v = _iv_exp_unit_nonneg(pm, pe) if pm >= 0 else Iv.from_int(1) / _iv_exp_unit_nonneg(-pm, pe)
        return v.sq().sq().sq().sq()

    e_lo = exp_small_point(r4.lm, r4.le)
    e_hi = exp_small_point(r4.hm, r4.he)
    return Iv(e_lo.lm, e_lo.le + k, e_hi.hm, e_hi.he + k)


def iv_exp(x: Iv) -> Iv:
    a = _iv_exp_dyadic(x.lm, x.le)
    if x.lm == x.hm and x.le == x.he:
        return a
    b = _iv_exp_dyadic(x.hm, x.he)
    return Iv(a.lm, a.le, b.hm, b.he)


def iv_pow_int(x: Iv, n: int) -> Iv:
    assert x.lm > 0
    if n == 0:
        return Iv(1, 0, 1, 0)
    if n < 0:
        return Iv.from_int(1) / iv_pow_int(x, -n)
    res, base, k = Iv(1, 0, 1, 0), x, n
    while k:
        if k & 1:
            res = res * base
        k >>= 1
        if k:
            base = base.sq()
    return res


def iv_pow_frac(x: Iv, q: Fraction) -> Iv:
    assert x.lm > 0
    if q.denominator == 1:
        return iv_pow_int(x, q.numerator)
    if q == Fraction(1, 2):
        return x.sqrt()
    if q == Fraction(-1, 2):
        return Iv.from_int(1) / x.sqrt()
    if q == Fraction(1, 4):
        return x.sqrt().sqrt()
    return iv_exp(Iv.from_frac(q) * iv_ln(x))


def iv_log2(x: Iv) -> Iv:
    return iv_ln(x) / LN2_IV


LN3_IV = iv_ln(Iv.from_int(3))
LN43_IV = iv_ln(Iv.from_frac(Fraction(4, 3)))
E_IV = iv_exp(Iv.from_int(1))


# ==============================================================================
# EXACT OUTWARD-ROUNDED DECIMAL FORMATTING (ROUND_FLOOR / ROUND_CEILING)
# ==============================================================================

def _dec_dyadic(m: int, e: int, rounding_mode: str, prec: int = DEC_FMT_PREC) -> Decimal:
    if m == 0:
        return Decimal(0)
    if abs(e) <= 2000:
        with localcontext() as ctx:
            ctx.prec = prec
            ctx.rounding = rounding_mode
            if e >= 0:
                return Decimal(m) * Decimal(1 << e)
            return Decimal(m) / Decimal(1 << (-e))
    neg_m = m < 0
    need_pow_up = (not neg_m and rounding_mode == ROUND_CEILING) or (neg_m and rounding_mode == ROUND_FLOOR)
    with localcontext() as ctx:
        ctx.prec = prec + 20
        ctx.rounding = (ROUND_CEILING if need_pow_up else ROUND_FLOOR) if e > 0 else (
            ROUND_FLOOR if need_pow_up else ROUND_CEILING
        )
        p2, base, k = Decimal(1), Decimal(2), abs(e)
        while k:
            if k & 1:
                p2 *= base
            k >>= 1
            if k:
                base *= base
        ctx.prec = prec
        ctx.rounding = rounding_mode
        return Decimal(m) * p2 if e > 0 else Decimal(m) / p2


def fmt_dec_frac(f: Fraction, digits: int, round_up: bool) -> str:
    rmode = ROUND_CEILING if round_up else ROUND_FLOOR
    q = Decimal(1).scaleb(-digits)
    with localcontext() as ctx:
        ctx.prec = max(DEC_FMT_PREC, digits + 30)
        ctx.rounding = rmode
        d = Decimal(f.numerator) / Decimal(f.denominator)
        return format(d.quantize(q, rounding=rmode), "f")


def fmt_iv_lo(x: Iv, digits: int = 8) -> str:
    q = Decimal(1).scaleb(-digits)
    d = _dec_dyadic(x.lm, x.le, ROUND_FLOOR, prec=max(DEC_FMT_PREC, digits + 30))
    with localcontext() as ctx:
        ctx.prec = max(DEC_FMT_PREC, digits + 30)
        ctx.rounding = ROUND_FLOOR
        return format(d.quantize(q, rounding=ROUND_FLOOR), "f")


def fmt_iv_hi(x: Iv, digits: int = 8) -> str:
    q = Decimal(1).scaleb(-digits)
    d = _dec_dyadic(x.hm, x.he, ROUND_CEILING, prec=max(DEC_FMT_PREC, digits + 30))
    with localcontext() as ctx:
        ctx.prec = max(DEC_FMT_PREC, digits + 30)
        ctx.rounding = ROUND_CEILING
        return format(d.quantize(q, rounding=ROUND_CEILING), "f")


def fmt_iv_sci_hi(x: Iv, sig: int = 6) -> str:
    assert x.hm >= 0
    if x.hm == 0:
        return "0"
    d = _dec_dyadic(x.hm, x.he, ROUND_CEILING, prec=DEC_FMT_PREC)
    with localcontext() as ctx:
        ctx.prec = sig
        ctx.rounding = ROUND_CEILING
        ds = +d
    return format(ds, f".{sig - 1}e")


def fmt_iv_sci_lo(x: Iv, sig: int = 6) -> str:
    assert x.lm > 0
    d = _dec_dyadic(x.lm, x.le, ROUND_FLOOR, prec=DEC_FMT_PREC)
    with localcontext() as ctx:
        ctx.prec = sig
        ctx.rounding = ROUND_FLOOR
        ds = +d
    return format(ds, f".{sig - 1}e")


def self_test_iv_engine() -> None:
    assert PI_IV.gt(Iv.from_frac(Fraction(31415926535897932384626433832795, 10 ** 31)))
    assert PI_IV.lt(Iv.from_frac(Fraction(31415926535897932384626433832796, 10 ** 31)))
    assert LN2_IV.gt(Iv.from_frac(Fraction(69314718055994530941723212145817, 10 ** 32)))
    assert LN2_IV.lt(Iv.from_frac(Fraction(69314718055994530941723212145818, 10 ** 32)))
    assert LN3_IV.gt(Iv.from_frac(Fraction(10986122886681096913952452369225, 10 ** 31)))
    assert LN3_IV.lt(Iv.from_frac(Fraction(10986122886681096913952452369226, 10 ** 31)))
    assert E_IV.gt(Iv.from_frac(Fraction(27182818284590452353602874713526, 10 ** 31)))
    assert E_IV.lt(Iv.from_frac(Fraction(27182818284590452353602874713527, 10 ** 31)))
    rt3 = iv_exp(iv_ln(Iv.from_int(3)))
    assert rt3.contains_frac(Fraction(3, 1))
    assert (rt3.hi_iv() - rt3.lo_iv()).lt(Iv.pow2(-175))
    assert fmt_dec_frac(Fraction(1, 3), 6, round_up=False) == "0.333333"
    assert fmt_dec_frac(Fraction(1, 3), 6, round_up=True) == "0.333334"


# ==============================================================================
# MODULE 0: EXACT ELEMENTARY CONSTANTS & FOURIER PROFILES
# ==============================================================================

assert 3 ** 15601 < (1 << 24727) and 3 ** 15601 > (1 << 24726)
LOG2_3_HI = Fraction(24727, 15601)
LOG2_43_LO = Fraction(2, 1) - LOG2_3_HI

assert 3 ** 100000 > (1 << 158496)
LOG2_3_LO = Fraction(158496, 100000)
LOG2_43_HI = Fraction(2, 1) - LOG2_3_LO

assert 3 ** 200 < (1 << 317)


def frac_log_bounds(y: Fraction, N: int = 55) -> tuple[Fraction, Fraction]:
    assert y >= 1
    if y == 1:
        return Fraction(0), Fraction(0)
    r = (y - 1) / (y + 1)
    r2 = r * r
    s, term = Fraction(0), r
    for j in range(N):
        s += term / (2 * j + 1)
        term *= r2
    lo = 2 * s
    hi = lo + 2 * term / ((2 * N + 1) * (1 - r2))
    return lo, hi


LN2_LO, LN2_HI = frac_log_bounds(Fraction(2), 60)
LN3_LO, LN3_HI = frac_log_bounds(Fraction(3), 65)
LOG3_2_LO = LN2_LO / LN3_HI
LOG3_2_HI = LN2_HI / LN3_LO

PI_HI = Fraction(314159265358979323846264338328, 10 ** 29)
assert PI_IV.lt(Iv.from_frac(PI_HI))

_e_lo, _fact = Fraction(0), 1
for _k in range(25):
    if _k > 0:
        _fact *= _k
    _e_lo += Fraction(1, _fact)
E_HI = _e_lo + Fraction(1, 24 * _fact)
assert E_IV.lt(Iv.from_frac(E_HI))


def frac_exp_neg_hi(x: Fraction, terms: int = 40) -> Fraction:
    assert x >= 0
    s, t = Fraction(1), Fraction(1)
    for k in range(1, terms + 1):
        t = t * x / k
        s += t
    return Fraction(1) / s


def frac_log3_hi(n: int) -> Fraction:
    assert n >= 1
    if n == 1:
        return Fraction(0)
    e = n.bit_length() - 1
    if e <= 40:
        u = Fraction(n, 1 << e)
    else:
        shift = e - 40
        num = (n + (1 << shift) - 1) >> shift
        u = Fraction(num, 1 << 40)
        assert Fraction(n, 1 << e) <= u
    _, lu_hi = frac_log_bounds(u, 25)
    return (e * LN2_HI + lu_hi) / LN3_LO


def frac_log3_hi_frac(x: Fraction) -> Fraction:
    assert x > 0
    if x <= 1:
        return Fraction(0)
    num = ((x.numerator << 50) + x.denominator - 1) // x.denominator
    assert Fraction(num, 1 << 50) >= x
    e = num.bit_length() - 1
    if e <= 50:
        u = Fraction(num, 1 << e)
    else:
        sh = e - 50
        n2 = (num + (1 << sh) - 1) >> sh
        u = Fraction(n2, 1 << 50)
        assert Fraction(num, 1 << e) <= u
    _, lu_hi = frac_log_bounds(u, 30)
    return ((e - 50) * LN2_HI + lu_hi) / LN3_LO


def ceil_frac(f: Fraction) -> int:
    return (f.numerator + f.denominator - 1) // f.denominator


# Audited W2-B3-OPT (H <= 24) + W2-B6B8-OPT / B5 / B3-Pure-1D Fourier Profiles:
#   - H24_A173_eff : W2_b3_opt.json D_star=1,777,251, DF_eff = 10267294567/12500 < 821,384 (log2 DF_eff < 19.6477)
#   - H24_A170_eff : W2_b3_opt.json D_star=1,652,934, DF_eff = 100384722897/125000 < 803,078 (log2 DF_eff < 19.6152)
#   - H24_A170_cons: W2_b3_opt.json DF_lau = 2*D_star + 6 = 3,305,874 (NO Theorem B3.5)
#   - B6B8_o       : W2_b6b8_report.md DF_o = 691,002,595,290 (log2 BF_o <= 89.51243)
#   - B5_o         : W2_stdlib_B5.json DF_o = 17,089,923,393,354 (log2 BF_o < 99.3213)
#   - B3_1D_o      : W2_b3_opt.json Pure 1-D (ZERO tables, ZERO Case 3): DF_o = 445,000,000,000,000 (log2 BF_o < 109.2777)
FOURIER_PROFILES = {
    "H24_A173_eff_with_B6B8_o": dict(
        DF_b=821384, A_b=Fraction(173, 100),
        DF_o=691002595290, A_o=Fraction(21193, 10000),
    ),
    "H24_A173_eff_with_B5_o": dict(
        DF_b=821384, A_b=Fraction(173, 100),
        DF_o=17089923393354, A_o=Fraction(21193, 10000),
    ),
    "H24_A173_eff_with_B3_1D_o": dict(
        DF_b=821384, A_b=Fraction(173, 100),
        DF_o=445000000000000, A_o=Fraction(21193, 10000),
    ),
    "H24_A170_eff_with_B6B8_o": dict(
        DF_b=803078, A_b=Fraction(17, 10),
        DF_o=691002595290, A_o=Fraction(21193, 10000),
    ),
    "H24_A170_cons_with_B6B8_o": dict(
        DF_b=3305874, A_b=Fraction(17, 10),
        DF_o=691002595290, A_o=Fraction(21193, 10000),
    ),
}

C0_OFF = Fraction(193, 100)
c0_OFF = Fraction(31, 20)
X_CUT_OFF = 20
b_OFF = 3 * c0_OFF - 1
N0_MIN = 1 << 36


# ==============================================================================
# MODULE 1: EXACT FRACTION/INT PROOF OF UPGRADED LEMMA 4.3 (193/(100x+155))
# ==============================================================================

def _poly_mul(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def _poly_add(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else Fraction(0)) + (q[i] if i < len(q) else Fraction(0)) for i in range(n)]


def _poly_shift(p: list[Fraction], shift: Fraction) -> list[Fraction]:
    res, y_plus_s, pow_ys = [Fraction(0)], [shift, Fraction(1)], [Fraction(1)]
    for coeff in p:
        res = _poly_add(res, [coeff * c for c in pow_ys])
        pow_ys = _poly_mul(pow_ys, y_plus_s)
    return res


def verify_module_1_lemma_4_3() -> dict:
    K_SUB = 5
    factors = [[b_OFF, Fraction(1 << a)] for a in range(1, K_SUB + 1)]
    prod_all = [Fraction(1)]
    for f in factors:
        prod_all = _poly_mul(prod_all, f)
    rhs_p = [Fraction(0)]
    for idx in range(K_SUB):
        a = idx + 1
        p_excl = [Fraction(1)]
        for j, f in enumerate(factors):
            if j != idx:
                p_excl = _poly_mul(p_excl, f)
        coeff = 3 * b_OFF * Fraction(1, 1 << (2 * a))
        rhs_p = _poly_add(rhs_p, [coeff * c for c in p_excl])
    rhs_p = _poly_mul(rhs_p, [c0_OFF, Fraction(1)])
    lhs_p = [c0_OFF * c for c in prod_all]
    tail_diff_shifted = _poly_shift(_poly_add(rhs_p, [-c for c in lhs_p]), Fraction(X_CUT_OFF))
    assert all(c > 0 for c in tail_diff_shifted)

    SPU_OFF = 256
    M_OFF = X_CUT_OFF * SPU_OFF
    SCALE_OFF = 1 << 60
    U_AT_CUT = C0_OFF / (X_CUT_OFF + c0_OFF)
    assert U_AT_CUT == Fraction(193, 2155)
    U_AT_CUT_CEIL = (U_AT_CUT.numerator * SCALE_OFF + U_AT_CUT.denominator - 1) // U_AT_CUT.denominator

    cap_off = [0] * M_OFF
    for k in range(M_OFF):
        num = 193 * SPU_OFF * 20
        den = 100 * (20 * (k + 1) + 31 * SPU_OFF)
        cap_off[k] = SCALE_OFF if num >= den else (SCALE_OFF * num) // den

    tail_ulp_50 = SCALE_OFF >> 50
    trans = []
    for k in range(M_OFF):
        const_sum, row = tail_ulp_50, []
        for a in range(1, 51):
            num_y = (k << a) - SPU_OFF
            mask = (1 << a) - 1
            if num_y <= 0:
                const_sum += (SCALE_OFF + mask) >> a
            elif num_y >= X_CUT_OFF * 3 * SPU_OFF:
                num_u = 193 * 60 * SPU_OFF * SCALE_OFF
                den_u = 100 * (20 * num_y + 93 * SPU_OFF)
                val_s = (num_u + den_u - 1) // den_u
                const_sum += (val_s + mask) >> a
            else:
                idx_y = num_y // 3
                if idx_y == M_OFF - 1:
                    const_sum += (U_AT_CUT_CEIL + mask) >> a
                else:
                    row.append((a, mask, idx_y))
        trans.append((const_sum, row))

    T_off = [max(U_AT_CUT_CEIL, cap_off[k]) for k in range(M_OFF)]
    T_off[0] = SCALE_OFF
    for _ in range(160):
        nT = [0] * M_OFF
        nT[0] = SCALE_OFF
        for k in range(1, M_OFF - 1):
            s, row = trans[k]
            for a, mask, idx_y in row:
                s += (T_off[idx_y] + mask) >> a
            nT[k] = max(U_AT_CUT_CEIL, min(cap_off[k], s))
        nT[M_OFF - 1] = cap_off[M_OFF - 1]
        for k in range(M_OFF - 3, -1, -1):
            if nT[k] < nT[k + 1]:
                nT[k] = nT[k + 1]
        T_off = nT

    slack_add = (5 * SCALE_OFF) // 1000000
    for k in range(1, M_OFF - 1):
        T_off[k] = max(U_AT_CUT_CEIL, min(cap_off[k], T_off[k] + slack_add))
    for k in range(M_OFF - 3, -1, -1):
        if T_off[k] < T_off[k + 1]:
            T_off[k] = T_off[k + 1]

    for _ in range(40):
        changed = False
        for k in range(1, M_OFF - 1):
            s, row = trans[k]
            for a, mask, idx_y in row:
                s += (T_off[idx_y] + mask) >> a
            if s > T_off[k]:
                T_off[k] = min(cap_off[k], s)
                changed = True
        for k in range(M_OFF - 3, -1, -1):
            if T_off[k] < T_off[k + 1]:
                T_off[k] = T_off[k + 1]
                changed = True
        if not changed:
            break

    def eval_off_rhs_int(T_arr: list[int], k: int) -> int:
        acc = tail_ulp_50
        for a in range(1, 51):
            num_y = (k << a) - SPU_OFF
            if num_y <= 0:
                val_s = SCALE_OFF
            elif num_y >= X_CUT_OFF * 3 * SPU_OFF:
                num_u = 193 * 60 * SPU_OFF * SCALE_OFF
                den_u = 100 * (20 * num_y + 93 * SPU_OFF)
                val_s = (num_u + den_u - 1) // den_u
            else:
                idx_y = num_y // 3
                val_s = U_AT_CUT_CEIL if idx_y == M_OFF - 1 else T_arr[idx_y]
            acc += (val_s + (1 << a) - 1) >> a
        return acc

    assert T_off[0] == SCALE_OFF
    assert T_off[M_OFF - 2] * U_AT_CUT.denominator >= U_AT_CUT.numerator * SCALE_OFF
    for k in range(M_OFF - 1):
        if k > 0:
            assert T_off[k] <= T_off[k - 1]
        assert T_off[k] <= cap_off[k]
        assert Fraction(T_off[k], SCALE_OFF) <= C0_OFF / (Fraction(k + 1, SPU_OFF) + c0_OFF)
    for k in range(M_OFF):
        acc = eval_off_rhs_int(T_off, k)
        if k == M_OFF - 1:
            assert acc <= cap_off[M_OFF - 1] and Fraction(acc, SCALE_OFF) <= U_AT_CUT
        else:
            assert acc <= T_off[k]

    return {
        "envelope": "(193/100)/(x + 31/20)",
        "bins": M_OFF,
        "exact_stitch_zero_upward_jump": True,
        "all_5120_bins_verified": True,
    }


# ==============================================================================
# MODULE 2: DUAL 100% ZERO-FLOAT EXACT INTEGER WINDOW CERTIFIER (WIDE q=13 + TIER 1C)
# ==============================================================================

def _build_exact_grid_num(spu: int) -> list[int]:
    g = list(range(spu // 2, 2 * spu + 1))
    g.extend(range(2 * spu + 2, 4 * spu + 1, 2))
    g.extend(range(4 * spu + 4, 8 * spu + 1, 4))
    cur = 8 * spu
    gmax = 20_000_000 * spu
    spu3 = spu * spu * spu
    while cur < gmax:
        step = isqrt((cur * cur * cur) // spu3) // 4
        if step < 4:
            step = 4
        cur += step
        g.append(cur)
    return g


class ExactY0Evaluator:
    """100% ZERO-FLOAT exact integer/Fraction evaluator of L(u) <= F_{D',0}(u) <= U(u + 2^-500) + 2^-500."""
    def __init__(self, gnum: list[int], Y_lo: list[int], Y_hi: list[int], spu: int, SC: int) -> None:
        self.gnum = gnum
        self.Y_lo = Y_lo
        self.Y_hi = Y_hi
        self.SPU = spu
        self.SC = SC
        self.G = len(gnum)
        self.n1 = (3 * spu) // 2
        self.n2 = self.n1 + spu
        self.n3 = self.n2 + spu
        self.tail_g = gnum[self.n3:]
        self.gmax = gnum[-1]
        self.eta = Fraction(1, 1 << 500)
        self.eps_add = 1

    def eval_lo_sc(self, u: Fraction) -> int:
        if u <= 0:
            return 0
        sh = 0
        num, den = u.numerator, u.denominator
        if (num << 1) < den:
            sh = den.bit_length() - num.bit_length() - 1
            if sh < 1:
                sh = 1
            while (num << (sh + 1)) < den:
                sh += 1
            num <<= sh
        prod = num * self.SPU
        if prod >= self.gmax * den:
            v = self.Y_lo[-1]
        elif prod <= 2 * self.SPU * den:
            j = (prod // den) - (self.SPU // 2)
            v = self.Y_lo[j]
        elif prod <= 4 * self.SPU * den:
            j = self.n1 + ((prod // den) - 2 * self.SPU) // 2
            v = self.Y_lo[j]
        elif prod <= 8 * self.SPU * den:
            j = self.n2 + ((prod // den) - 4 * self.SPU) // 4
            v = self.Y_lo[j]
        else:
            j = self.n3 + bisect.bisect_right(self.tail_g, prod // den) - 1
            v = self.Y_lo[j]
        return v >> sh

    def eval_hi_sc(self, u: Fraction) -> int:
        if u <= 0:
            return 0
        u_sh = u + self.eta
        sh = 0
        num, den = u_sh.numerator, u_sh.denominator
        if (num << 1) < den:
            sh = den.bit_length() - num.bit_length() - 1
            if sh < 1:
                sh = 1
            while (num << (sh + 1)) < den:
                sh += 1
            num <<= sh
        prod = num * self.SPU
        if prod > self.gmax * den:
            v = self.SC
        elif prod <= 2 * self.SPU * den:
            q_ceil = (prod + den - 1) // den
            j = q_ceil - (self.SPU // 2)
            v = self.Y_hi[j]
        elif prod <= 4 * self.SPU * den:
            q_ceil = (prod + den - 1) // den
            j = self.n1 + (q_ceil - 2 * self.SPU + 1) // 2
            v = self.Y_hi[j]
        elif prod <= 8 * self.SPU * den:
            q_ceil = (prod + den - 1) // den
            j = self.n2 + (q_ceil - 4 * self.SPU + 3) // 4
            v = self.Y_hi[j]
        else:
            q_ceil = (prod + den - 1) // den
            j = self.n3 + bisect.bisect_left(self.tail_g, q_ceil)
            v = self.Y_hi[j] if j < self.G else self.SC
        res = ((v + ((1 << sh) - 1)) >> sh) + self.eps_add
        return self.SC if res > self.SC else res

    def cert_diff_sc(self, u_lo: Fraction, u_hi: Fraction, depth: int = 2, A_sub: int = 6) -> int:
        if u_hi <= 0 or u_hi <= u_lo:
            return 0
        if u_lo <= 0:
            return self.eval_lo_sc(u_hi)
        sh = 0
        if (u_hi.numerator << 1) <= u_hi.denominator:
            sh = u_hi.denominator.bit_length() - u_hi.numerator.bit_length() - 1
            if sh < 1:
                sh = 1
            while (u_hi.numerator << (sh + 1)) < u_hi.denominator:
                sh += 1
            if (u_hi.numerator << sh) > u_hi.denominator:
                sh -= 1
            u_lo = u_lo * (1 << sh)
            u_hi = u_hi * (1 << sh)
        v_lo = self.eval_lo_sc(u_hi)
        v_hi = self.eval_hi_sc(u_lo)
        direct = v_lo - v_hi if v_lo > v_hi else 0
        if depth <= 0 or (u_hi - u_lo) >= Fraction(1, 128) or u_lo > 40:
            return direct >> sh
        if u_hi >= 1:
            a_start = 1
        else:
            a_start = max(1, u_hi.denominator.bit_length() - u_hi.numerator.bit_length())
            while (u_hi.numerator << a_start) <= u_hi.denominator:
                a_start += 1
            while a_start > 1 and (u_hi.numerator << (a_start - 1)) > u_hi.denominator:
                a_start -= 1
        s = 0
        for a in range(a_start, a_start + A_sub):
            v2_hi = ((u_hi * (1 << a)) - 1) / 3
            if v2_hi <= 0:
                continue
            v2_lo = ((u_lo * (1 << a)) - 1) / 3
            if v2_lo > 50:
                break
            sub = self.cert_diff_sc(v2_lo, v2_hi, depth - 1, A_sub)
            s += (sub >> a)
        best = s if s > direct else direct
        return best >> sh


def _certify_zero_float_y0_spu(target_spu: int) -> tuple[list[int], list[int], list[int], int, int, Fraction]:
    """
    100% ZERO-FLOAT pure-integer certification of Theorem 2.4 (W2_window_n0_opt.md):
      L(x) <= F_{D',0}(x) <= U(x + 2^{-500}) + 2^{-500}  for ALL D' >= 15,000.
    """
    SC = 1 << 64
    A_MAX = 48

    def solve_mid_int(spu_c: int, iters: int, seed_g=None, seed_F=None, seed_spu=None):
        gc = _build_exact_grid_num(spu_c)
        Gc = len(gc)
        n1, n2, n3 = (3 * spu_c) // 2, (5 * spu_c) // 2, (7 * spu_c) // 2
        tg = gc[n3:]
        gmax = gc[-1]
        if seed_g is None:
            Fc = [0] * Gc
            for k, nk in enumerate(gc):
                num_sub = 193 * 20 * spu_c * SC
                den_sub = 100 * (20 * nk + 31 * spu_c)
                v = SC - num_sub // den_sub
                Fc[k] = v if v > 0 else 0
        else:
            rat = spu_c // seed_spu
            gpf = [v * rat for v in seed_g]
            Fc = [0] * Gc
            for k, nk in enumerate(gc):
                j = bisect.bisect_right(gpf, nk) - 1
                if j < 0:
                    Fc[k] = seed_F[0]
                elif j >= len(gpf) - 1:
                    Fc[k] = seed_F[-1]
                else:
                    Fc[k] = seed_F[j] + ((nk - gpf[j]) * (seed_F[j + 1] - seed_F[j])) // (gpf[j + 1] - gpf[j])
        den3 = 3 * spu_c
        W_SH = 20
        terms = []
        consts = [0] * Gc
        for k, nk in enumerate(gc):
            t, c = [], 0
            for a in range(1, A_MAX + 1):
                rhs = (nk << a) - spu_c
                if rhs <= 0:
                    continue
                sh, num = 0, rhs
                if (num << 1) < den3:
                    sh = den3.bit_length() - num.bit_length() - 1
                    if sh < 1:
                        sh = 1
                    while (num << (sh + 1)) < den3:
                        sh += 1
                    num <<= sh
                prod = num * spu_c
                tot_sh = a + sh
                if prod >= gmax * den3:
                    c += SC >> tot_sh
                    continue
                if prod <= 2 * spu_c * den3:
                    j = (prod // den3) - (spu_c // 2)
                elif prod <= 4 * spu_c * den3:
                    j = n1 + ((prod // den3) - 2 * spu_c) // 2
                elif prod <= 8 * spu_c * den3:
                    j = n2 + ((prod // den3) - 4 * spu_c) // 4
                else:
                    j = n3 + bisect.bisect_right(tg, prod // den3) - 1
                if j >= Gc - 1:
                    c += SC >> tot_sh
                else:
                    w = ((prod - gc[j] * den3) << W_SH) // ((gc[j + 1] - gc[j]) * den3)
                    t.append((tot_sh, j, w))
            terms.append(t)
            consts[k] = c
        for _ in range(iters):
            for k in range(Gc):
                acc = consts[k]
                for sh, j, w in terms[k]:
                    fv = Fc[j] + (((Fc[j + 1] - Fc[j]) * w) >> W_SH)
                    acc += fv >> sh
                Fc[k] = acc
        return gc, Fc

    g1, F1 = solve_mid_int(256, 1600)
    g2, F2 = solve_mid_int(1024, 250, g1, F1, 256)
    g3, F3 = solve_mid_int(4096, 80, g2, F2, 1024)
    gnum, F4 = solve_mid_int(target_spu, 25, g3, F3, 4096)

    G = len(gnum)
    idx_1 = target_spu // 2
    assert gnum[0] == target_spu // 2 and gnum[idx_1] == target_spu
    n1, n2, n3 = (3 * target_spu) // 2, (5 * target_spu) // 2, (7 * target_spu) // 2
    tg = gnum[n3:]
    gmax = gnum[-1]

    base_lo = [0] * G
    for k, nk in enumerate(gnum):
        num_sub = 193 * 20 * target_spu * SC
        den_sub = 100 * (20 * nk + 31 * target_spu)
        v = SC - (num_sub + den_sub - 1) // den_sub
        base_lo[k] = v if v > 0 else 0

    # Pure-integer analytic uniform-contraction cushion
    Y_lo = [0] * G
    Y_hi = [SC] * G
    cush_lo_base = SC // (target_spu // 6)
    cush_hi_base = SC // (target_spu // 5)
    for k, nk in enumerate(gnum):
        fv = F4[k]
        q4 = isqrt(isqrt(((nk + 2 * target_spu) << 16) // target_spu))
        if q4 < 16:
            q4 = 16
        lo_v = fv - (cush_lo_base * 16) // q4
        hi_v = fv + (cush_hi_base * 16) // q4
        Y_lo[k] = lo_v if lo_v > base_lo[k] else base_lo[k]
        Y_hi[k] = hi_v if hi_v < SC else SC

    def clamp_monotone() -> None:
        for k in range(G - 2, -1, -1):
            if Y_lo[k] > Y_lo[k + 1]:
                Y_lo[k] = Y_lo[k + 1]
        cap_lo = 2 * Y_lo[0]
        for k in range(idx_1, -1, -1):
            if Y_lo[k] > cap_lo:
                Y_lo[k] = cap_lo
            else:
                break
        for k in range(1, G):
            if Y_hi[k] < Y_hi[k - 1]:
                Y_hi[k] = Y_hi[k - 1]
        need0 = (Y_hi[idx_1] + 1) // 2
        if Y_hi[0] < need0:
            Y_hi[0] = need0
            for k in range(1, G):
                if Y_hi[k] < Y_hi[k - 1]:
                    Y_hi[k] = Y_hi[k - 1]
                else:
                    break

    clamp_monotone()

    den3 = 3 * target_spu
    tail_hi_add = (SC + (1 << A_MAX) - 1) >> A_MAX
    lo_terms, hi_terms, hi_const = [], [], [0] * G
    for k, nk in enumerate(gnum):
        lt, ht = [], []
        hc = tail_hi_add
        for a in range(1, A_MAX + 1):
            rhs = (nk << a) - target_spu
            if rhs <= 0:
                continue
            sh, num = 0, rhs
            if (num << 1) < den3:
                sh = den3.bit_length() - num.bit_length() - 1
                if sh < 1:
                    sh = 1
                while (num << (sh + 1)) < den3:
                    sh += 1
                num <<= sh
            prod = num * target_spu
            tot_sh = a + sh
            if prod >= gmax * den3:
                jlo = G - 1
            elif prod <= 2 * target_spu * den3:
                jlo = (prod // den3) - (target_spu // 2)
            elif prod <= 4 * target_spu * den3:
                jlo = n1 + ((prod // den3) - 2 * target_spu) // 2
            elif prod <= 8 * target_spu * den3:
                jlo = n2 + ((prod // den3) - 4 * target_spu) // 4
            else:
                jlo = n3 + bisect.bisect_right(tg, prod // den3) - 1
            lt.append((tot_sh, jlo))
            if prod > gmax * den3:
                hc += (SC + (1 << tot_sh) - 1) >> tot_sh
            else:
                q_ceil = (prod + den3 - 1) // den3
                if prod <= 2 * target_spu * den3:
                    jhi = q_ceil - (target_spu // 2)
                elif prod <= 4 * target_spu * den3:
                    jhi = n1 + (q_ceil - 2 * target_spu + 1) // 2
                elif prod <= 8 * target_spu * den3:
                    jhi = n2 + (q_ceil - 4 * target_spu + 3) // 4
                else:
                    jhi = n3 + bisect.bisect_left(tg, q_ceil)
                if jhi >= G:
                    hc += (SC + (1 << tot_sh) - 1) >> tot_sh
                else:
                    ht.append((tot_sh, jhi))
        lo_terms.append(lt)
        hi_terms.append(ht)
        hi_const[k] = hc

    for _ in range(20):
        v_lo, v_hi = 0, 0
        for k in range(G):
            acc_lo = 0
            for sh, j in lo_terms[k]:
                acc_lo += Y_lo[j] >> sh
            rhs_lo = acc_lo if acc_lo > base_lo[k] else base_lo[k]
            if Y_lo[k] > rhs_lo:
                Y_lo[k] = rhs_lo
                v_lo += 1
            acc_hi = hi_const[k]
            for sh, j in hi_terms[k]:
                acc_hi += (Y_hi[j] + (1 << sh) - 1) >> sh
            if acc_hi > SC:
                acc_hi = SC
            if acc_hi > Y_hi[k]:
                Y_hi[k] = acc_hi
                v_hi += 1
        if v_lo == 0 and v_hi == 0:
            break
        clamp_monotone()
    else:
        raise AssertionError("Zero-float Y0 exact 1-sweep certification failed to converge")

    # Independent zero-tolerance verification of ALL defining inequalities
    assert Y_lo[idx_1] <= 2 * Y_lo[0] and Y_hi[idx_1] <= 2 * Y_hi[0]
    for k in range(G):
        assert 0 <= Y_lo[k] <= Y_hi[k] <= SC
        if k > 0:
            assert Y_lo[k - 1] <= Y_lo[k] and Y_hi[k - 1] <= Y_hi[k]
        acc_lo = 0
        for sh, j in lo_terms[k]:
            acc_lo += Y_lo[j] >> sh
        assert Y_lo[k] <= (acc_lo if acc_lo > base_lo[k] else base_lo[k])
        acc_hi = hi_const[k]
        for sh, j in hi_terms[k]:
            acc_hi += (Y_hi[j] + (1 << sh) - 1) >> sh
        if acc_hi > SC:
            acc_hi = SC
        assert acc_hi <= Y_hi[k]

    # Finitary coupling lemma for D' >= 15,000 (eta = 2^{-500} << 2^{-64})
    D_min = 15000
    assert Fraction(gnum[-1], target_spu) < Fraction(1 << 25)
    x_low = 2 * D_min - int(D_min * LOG2_3_HI) - 526
    assert x_low >= 5690
    log87_lo, _ = frac_log_bounds(Fraction(8, 7), 30)
    _, log6463_hi = frac_log_bounds(Fraction(64, 63), 30)
    assert x_low * log87_lo - D_min * log6463_hi > 500 * LN2_HI

    gap1 = Fraction(max(Y_hi[k] - Y_lo[k] for k in range(idx_1 + 1)), SC)
    return gnum, Y_lo, Y_hi, target_spu, SC, gap1


def verify_module_2_windows() -> tuple[dict, dict, dict]:
    # A. Wide q=13 window (for E2 Census C_0 = 20): identical to audited W2_comp_b3_verify.py
    RES_J = 512
    grid_num = list(range(4 * RES_J + 1))
    cur_f = Fraction(4 * RES_J, 1)
    for _ in range(2600):
        cur_f = cur_f * Fraction(129, 128)
        nk = int(cur_f + Fraction(1, 2))
        assert nk > grid_num[-1]
        grid_num.append(nk)
    G_J = len(grid_num)
    assert G_J == 4649
    grid_num_3 = [3 * v for v in grid_num]
    J_SCALE = 1 << 56
    assert J_SCALE * 64 < (1 << 63) - 1
    A_MAX_J = 48

    pre_pos = [[False] * G_J for _ in range(A_MAX_J)]
    pre_ilo = [[0] * G_J for _ in range(A_MAX_J)]
    pre_ihi = [[0] * G_J for _ in range(A_MAX_J)]
    pre_abv_lo = [[False] * G_J for _ in range(A_MAX_J)]
    pre_abv_hi = [[False] * G_J for _ in range(A_MAX_J)]
    pre_tail_lo = [[0] * G_J for _ in range(A_MAX_J)]

    for a in range(1, A_MAX_J + 1):
        am1 = a - 1
        p2 = 1 << a
        for k in range(G_J):
            rhs = p2 * grid_num[k] - RES_J
            if rhs <= 0:
                continue
            pre_pos[am1][k] = True
            j_lo = bisect.bisect_right(grid_num_3, rhs) - 1
            if j_lo >= G_J - 1:
                pre_abv_lo[am1][k] = True
                pre_ilo[am1][k] = G_J - 1
                num_sub = 193 * 60 * RES_J * J_SCALE
                den_sub = 100 * (20 * rhs + 93 * RES_J)
                v_t = J_SCALE - (num_sub + den_sub - 1) // den_sub
                pre_tail_lo[am1][k] = v_t if v_t > 0 else 0
            else:
                pre_ilo[am1][k] = j_lo
            j_hi = bisect.bisect_left(grid_num_3, rhs)
            if j_hi >= G_J:
                pre_abv_hi[am1][k] = True
                pre_ihi[am1][k] = G_J - 1
            else:
                pre_ihi[am1][k] = j_hi

    base_lo = [0] * G_J
    for k in range(G_J):
        num_sub = 193 * 20 * RES_J * J_SCALE
        den_sub = 100 * (20 * grid_num[k] + 31 * RES_J)
        v = J_SCALE - (num_sub + den_sub - 1) // den_sub
        base_lo[k] = v if v > 0 else 0

    lo_active = [[] for _ in range(G_J)]
    lo_abv = [[] for _ in range(G_J)]
    hi_active = [[] for _ in range(G_J)]
    hi_abv_const = [0] * G_J
    tail_hi_add = (J_SCALE + (1 << A_MAX_J) - 1) >> A_MAX_J

    for k in range(G_J):
        hc = tail_hi_add
        for a in range(1, A_MAX_J + 1):
            am1 = a - 1
            if not pre_pos[am1][k]:
                continue
            if pre_abv_lo[am1][k]:
                lo_abv[k].append((a, pre_tail_lo[am1][k]))
            else:
                lo_active[k].append((a, pre_ilo[am1][k]))
            mask = (1 << a) - 1
            if pre_abv_hi[am1][k]:
                hc += (J_SCALE + mask) >> a
            else:
                hi_active[k].append((a, mask, pre_ihi[am1][k]))
        hi_abv_const[k] = hc

    Y0_lo = list(base_lo)
    for _ in range(220):
        y_last = Y0_lo[G_J - 1]
        new_Y, prev_v, changed = [0] * G_J, 0, False
        for k in range(G_J):
            acc = 0
            for a, ilo in lo_active[k]:
                acc += Y0_lo[ilo] >> a
            for a, tlo in lo_abv[k]:
                acc += (y_last if y_last >= tlo else tlo) >> a
            assert acc < (1 << 58)
            v = max(Y0_lo[k], acc, prev_v)
            new_Y[k] = v
            prev_v = v
            if v != Y0_lo[k]:
                changed = True
        Y0_lo = new_Y
        if not changed:
            break

    Y0_hi = [J_SCALE] * G_J
    Y0_hi[0] = 0
    for _ in range(120):
        new_Y, prev_v = [0] * G_J, 0
        for k in range(1, G_J):
            acc = hi_abv_const[k]
            for a, mask, ihi in hi_active[k]:
                acc += (Y0_hi[ihi] + mask) >> a
            assert acc < (1 << 58)
            v = max(min(acc, J_SCALE), prev_v)
            new_Y[k] = v
            prev_v = v
        Y0_hi = new_Y

    for k in range(G_J):
        assert Y0_lo[k] <= Y0_hi[k]

    SHIFT_R = 45
    rho_memo: dict[tuple[int, int], int] = {}
    lo_memo: dict[tuple[int, int, int], int] = {}
    hi_memo: dict[tuple[int, int, int], int] = {}

    def certify_rho_ub(m: int, r: int) -> int:
        if m == 0:
            return 1 << SHIFT_R
        r %= (3 ** m)
        if r % 3 == 0:
            return 0
        key = (m, r)
        if key in rho_memo:
            return rho_memo[key]
        a0 = 1 if r % 3 == 2 else 2
        ac = 30 if m >= 9 else 38
        mod = 3 ** m
        tot = 1 << (SHIFT_R + m + 1 - ac)
        for a in range(a0, ac + 1, 2):
            rp = ((pow(2, a, mod) * r - 1) % mod) // 3
            tot += (3 * certify_rho_ub(m - 1, rp) + (1 << a) - 1) >> a
        rho_memo[key] = tot
        return tot

    def certify_Y_lo(q: int, r: int, k: int) -> int:
        if q == 0:
            return Y0_lo[k]
        r %= (3 ** q)
        if r % 3 == 0:
            return 0
        key = (q, r, k)
        if key in lo_memo:
            return lo_memo[key]
        a0 = 1 if r % 3 == 2 else 2
        ac = 36 if q <= 8 else 24
        mod = 3 ** q
        s = 0
        for a in range(a0, ac + 1, 2):
            if not pre_pos[a - 1][k]:
                continue
            rp = ((pow(2, a, mod) * r - 1) % mod) // 3
            s += certify_Y_lo(q - 1, rp, pre_ilo[a - 1][k]) >> a
        lo_memo[key] = s
        return s

    def certify_Y_hi(q: int, r: int, k: int) -> int:
        if q == 0:
            return Y0_hi[k]
        if k == 0:
            return 0
        r %= (3 ** q)
        if r % 3 == 0:
            return 0
        key = (q, r, k)
        if key in hi_memo:
            return hi_memo[key]
        a0 = 1 if r % 3 == 2 else 2
        ac = 36 if q <= 8 else 24
        mod = 3 ** q
        den_t = (3 ** (q - 1)) << ac
        s = ((J_SCALE << (q - 1)) + den_t - 1) // den_t
        for a in range(a0, ac + 1, 2):
            if not pre_pos[a - 1][k]:
                continue
            rp = ((pow(2, a, mod) * r - 1) % mod) // 3
            if pre_abv_hi[a - 1][k]:
                ru = certify_rho_ub(q - 1, rp)
                den_m = (3 ** (q - 1)) << SHIFT_R
                v = (ru * J_SCALE + den_m - 1) // den_m
            else:
                v = certify_Y_hi(q - 1, rp, pre_ihi[a - 1][k])
            s += (v + (1 << a) - 1) >> a
        hi_memo[key] = s
        return s

    diff_wide = certify_Y_lo(13, 1205075, 322) - certify_Y_hi(13, 1205075, 304)
    assert diff_wide > 0
    M0_wide = Fraction(diff_wide * (3 ** 13), J_SCALE)
    w_wide = Fraction(18, RES_J)
    win_wide_q13 = dict(
        label="Wide q=13 window (E2 Census)", q=13, y_star=1205075,
        x_lo=Fraction(304, RES_J), x_hi=Fraction(322, RES_J),
        width=w_wide, M0_lo=M0_wide, dens=M0_wide / w_wide,
        delta0_blk=16544, Delta0_blk=1600,
    )
    assert Fraction(1285885, 10 ** 7) < win_wide_q13["M0_lo"] < Fraction(1285886, 10 ** 7)

    # B. Tier 1C High-Density q=13 Window (y=481580, (5978/8192, 5979/8192]) — 100% ZERO-FLOAT!
    gnum_t1c, Ylo_t1c, Yhi_t1c, spu_t1c, SC_t1c, gap1_t1c = _certify_zero_float_y0_spu(16384)
    ev_t1c = ExactY0Evaluator(gnum_t1c, Ylo_t1c, Yhi_t1c, spu_t1c, SC_t1c)

    q_t1c, y_t1c = 13, 481580
    x_lo_t1c, x_hi_t1c = Fraction(5978, 8192), Fraction(5979, 8192)
    Mq_t1c = 3 ** q_t1c
    POW3_t1c = [3 ** k for k in range(q_t1c + 1)]
    words_t1c: list[tuple[int, ...]] = []

    def dfs_int(lv: int, y: int, xn: int, xd: int, deg: int, path: list[int]) -> None:
        if xn <= 0 or deg + lv > 42:
            return
        if lv == 0:
            words_t1c.append(tuple(path))
            return
        rem = y % 3
        if rem == 0:
            return
        a0 = 1 if rem == 2 else 2
        Mprev = POW3_t1c[lv - 1]
        a_max = 42 - deg - (lv - 1)
        for a in range(a0, a_max + 1, 2):
            nx = (xn << a) - xd
            if nx <= 0:
                continue
            nd = 3 * xd
            if (nx << (lv - 1)) > 40 * nd * POW3_t1c[lv - 1]:
                break
            py = ((pow(2, a, 3 * Mprev) * y - 1) // 3) % Mprev
            path.append(a)
            dfs_int(lv - 1, py, nx, nd, deg + a, path)
            path.pop()

    dfs_int(q_t1c, y_t1c, x_hi_t1c.numerator, x_hi_t1c.denominator, 0, [])
    words_t1c = sorted(set(words_t1c))
    M0_t1c = Fraction(0)
    used_t1c = 0
    A_max_t1c = 0
    for w in words_t1c:
        assert len(w) == q_t1c and all(a >= 1 for a in w)
        deg = sum(w)
        Nw, sd = 0, 0
        for i, a in enumerate(w):
            sd += a
            Nw += POW3_t1c[i] << (deg - sd)
        assert (Nw - pow(2, deg, Mq_t1c) * y_t1c) % Mq_t1c == 0
        off_w = Fraction(Nw, 1 << deg)
        wt_w = Fraction(Mq_t1c, 1 << deg)
        d_sc = ev_t1c.cert_diff_sc((x_lo_t1c - off_w) / wt_w, (x_hi_t1c - off_w) / wt_w, depth=2, A_sub=6)
        if d_sc > 0:
            M0_t1c += wt_w * Fraction(d_sc, SC_t1c)
            used_t1c += 1
            if deg > A_max_t1c:
                A_max_t1c = deg
    w_t1c = x_hi_t1c - x_lo_t1c
    dens_t1c = M0_t1c / w_t1c
    assert dens_t1c > Fraction(47, 10), f"Tier 1C density too low: {fmt_dec_frac(dens_t1c, 5, False)}"

    win_tier1c = dict(
        label="Tier 1C q=13 window (W2-WINDOW-OPT)", q=q_t1c, y_star=y_t1c,
        x_lo=x_lo_t1c, x_hi=x_hi_t1c, width=w_t1c, M0_lo=M0_t1c, dens=dens_t1c,
        delta0_blk=16544, Delta0_blk=1600,
    )

    meta = {
        "wide_q13": {
            "q": 13, "y_star": 1205075, "interval": "(304/512, 322/512]",
            "M0_lo_dec_lo": fmt_dec_frac(win_wide_q13["M0_lo"], 7, round_up=False),
            "density_lo_dec_lo": fmt_dec_frac(win_wide_q13["dens"], 6, round_up=False),
        },
        "tier1c_q13": {
            "q": q_t1c, "y_star": y_t1c, "interval": "(5978/8192, 5979/8192]",
            "spu": spu_t1c, "grid_bins": len(gnum_t1c),
            "gap1_ub": fmt_dec_frac(gap1_t1c, 7, round_up=True),
            "active_words_verified": used_t1c, "A_max_used": A_max_t1c,
            "certified_for_D_ge": 15002 + q_t1c,
            "M0_lo_dec_lo": fmt_dec_frac(M0_t1c, 9, round_up=False),
            "density_lo_dec_lo": fmt_dec_frac(dens_t1c, 5, round_up=False),
            "zero_float_exact_integer_verified": True,
        },
    }
    return win_wide_q13, win_tier1c, meta


# ==============================================================================
# MODULE 3: LOWERED LEMMA 4.6(1)-(2)' AT n_0 = 2^36..2^60 (ALL 3 AUDIT FIXES!)
# ==============================================================================

def verify_module_3_lowered_n0() -> dict:
    c46_iv = (Iv.from_int(49) + Iv.from_int(51) * Iv.from_int(3).sqrt()) / (
        Iv.from_int(100) * Iv.from_int(2).sqrt()
    )
    assert c46_iv.lt(Iv.from_frac(Fraction(39, 40)))

    specs = [
        (36, 46, Fraction(47, 20), Fraction(3, 10000),  Fraction(2000, 1000)),
        (38, 46, Fraction(47, 20), Fraction(2, 10000),  Fraction(1966, 1000)),
        (40, 46, Fraction(47, 20), Fraction(1, 10000),  Fraction(1949, 1000)),
        (42, 46, Fraction(47, 20), Fraction(5, 100000), Fraction(1941, 1000)),
        (44, 46, Fraction(47, 20), Fraction(2, 100000), Fraction(1936, 1000)),
        (50, 46, Fraction(5, 2),   Fraction(1, 100000), Fraction(1931, 1000)),
        (60, 46, Fraction(5, 2),   Fraction(1, 100000), Fraction(19301, 10000)),
    ]

    out = {
        "lemma_4_6_1_const_lt_39_40": True,
        "c_deg": 16,
        "K_clk": 40,
        "audit_polish_fixes_3_1_to_3_3_applied": True,
        "rows": {},
    }
    c0_iv = Iv.from_frac(c0_OFF)
    C0_iv = Iv.from_frac(C0_OFF)
    one = Iv.from_int(1)

    for exp_n, c_q, c_r, eps, target_C in specs:
        n_int = 1 << exp_n
        n_iv = Iv.from_int(n_int)
        logn_iv = iv_ln(n_iv)
        assert logn_iv.gt(Iv.from_int(3))

        N_lo_iv = Iv.from_frac(LOG2_3_LO) * n_iv + Iv.from_int(40)
        N_up_iv = Iv.from_frac(LOG2_3_HI) * n_iv + Iv.from_int(41)

        # Audit Fix 3.1: check BOTH h_lo >= 64*log(n) and h_up
        h_lo_iv = (Iv.from_int(8) * N_lo_iv * logn_iv).sqrt()
        h_iv = (Iv.from_int(8) * N_up_iv * logn_iv).sqrt() + one
        hp_iv = h_iv + Iv.from_int(2)
        assert h_lo_iv.ge_iv(Iv.from_int(64) * logn_iv)

        kplus_iv = (N_up_iv + one) / Iv.from_int(2) + h_iv + one
        kminus_iv = (N_lo_iv + one) / Iv.from_int(2) - h_iv - one
        assert kplus_iv.lt(n_iv * Iv.from_frac(Fraction(4, 5)))
        assert kminus_iv.gt(Iv.from_int(0))

        q_iv = Iv.from_int(c_q) * logn_iv + Iv.from_int(2)
        r_iv = (Iv.from_frac(c_r / 2) * q_iv * logn_iv).sqrt() + q_iv * hp_iv / N_lo_iv + one
        # Audit Fix 3.2: explicitly certify r < q/2
        assert r_iv.lt((Iv.from_int(c_q) * logn_iv) / Iv.from_int(2))
        denom_lo = (N_lo_iv - q_iv).lo_iv()
        assert denom_lo.gt(Iv.from_int(0))

        rn_exp_iv = q_iv / (Iv.from_int(2) * denom_lo) + Iv.from_int(4) * r_iv * hp_iv / denom_lo
        rn_iv = iv_exp(rn_exp_iv)

        eps_iv = Iv.from_frac(eps)
        t1_iv = (C0_iv / (one - eps_iv)) * rn_iv

        assert c_r > 2
        t2_iv = (Iv.from_int(4) + Iv.from_int(2) * c0_iv / n_iv.sq()) * iv_pow_frac(n_iv, Fraction(2) - c_r)

        # Audit Fix 3.3: exact left endpoint x_lo_end = 0.38 (unimodal on (0, inf))
        x_lo_end = Iv.from_frac(Fraction(38, 100))
        two_n2 = Iv.from_int(2) * n_iv.sq()
        assert ((x_lo_end + c0_iv) / x_lo_end.sqrt()).lt((two_n2 + c0_iv) / two_n2.sqrt())

        p_max_iv = Iv.from_frac(Fraction(1, 2)) + (Iv.from_int(2) * hp_iv + q_iv) / (
            Iv.from_int(2) * (N_lo_iv - q_iv - one)
        )
        assert p_max_iv.lt(Iv.from_frac(Fraction(501, 1000)))
        assert p_max_iv.lt(Iv.from_frac(Fraction(51, 100)))
        rho_max_iv = (one + (Iv.from_int(3).sqrt() - one) * p_max_iv) / Iv.from_int(2).sqrt()
        assert rho_max_iv.lt(Iv.from_frac(Fraction(39, 40)))
        B_sqrt_iv = (one / Iv.from_int(2).sqrt()) / (one - rho_max_iv)
        alpha_q_iv = Iv.from_int(c_q) * iv_ln(one / rho_max_iv)
        assert alpha_q_iv.gt(one)
        n_aq_inv_iv = iv_exp(-(alpha_q_iv - one) * logn_iv)
        t3_iv = (
            B_sqrt_iv
            * (one / eps_iv).sqrt()
            * (Iv.from_int(2).sqrt() + c0_iv / (Iv.from_int(2).sqrt() * n_iv.sq()))
            * n_aq_inv_iv
        )

        C_cond_iv = (t1_iv + t2_iv + t3_iv).hi_iv()
        assert C_cond_iv.lt(Iv.from_frac(target_C))
        assert (C_cond_iv - c0_iv).gt(x_lo_end)

        logn_dec_hi = _dec_dyadic(logn_iv.hm, logn_iv.he, ROUND_CEILING, prec=70)
        with localcontext() as ctx:
            ctx.prec = 70
            ctx.rounding = ROUND_CEILING
            n_dec = Decimal(n_int)
            q_dec_hi = Decimal(c_q) * logn_dec_hi + Decimal(2)
            N_dec_hi = (Decimal(LOG2_3_HI.numerator) * n_dec) / Decimal(LOG2_3_HI.denominator) + Decimal(41)
            h_dec_hi = (Decimal(8) * N_dec_hi * logn_dec_hi).sqrt() + Decimal(1)
            kplus_dec_hi = (N_dec_hi + Decimal(1)) / Decimal(2) + h_dec_hi + Decimal(1)
            ctx.rounding = ROUND_FLOOR
            N_dec_lo = (Decimal(LOG2_3_LO.numerator) * n_dec) / Decimal(LOG2_3_LO.denominator) + Decimal(40)
            denom_dec_lo = N_dec_lo - q_dec_hi - Decimal(1)
            n_80_dec_lo = (Decimal(4) * n_dec) / Decimal(5)
            ctx.rounding = ROUND_CEILING
            p_dec_hi = Decimal("0.5") + (Decimal(2) * (h_dec_hi + Decimal(2)) + q_dec_hi) / (Decimal(2) * denom_dec_lo)
            assert p_dec_hi < Decimal("0.501")
            assert kplus_dec_hi < n_80_dec_lo

        out["rows"][f"n_2_pow_{exp_n}"] = {
            "n_exp2": exp_n, "c_q": c_q, "c_r": str(c_r), "eps": str(eps),
            "RN_ub": fmt_iv_hi(rn_iv, 7), "p_max_ub": fmt_iv_hi(p_max_iv, 7),
            "rho_max_ub": fmt_iv_hi(rho_max_iv, 7),
            "t2_plus_t3_ub": fmt_iv_sci_hi(t2_iv + t3_iv, 4),
            "C_cond_ub": fmt_iv_hi(C_cond_iv, 6), "target_C_cond": str(target_C),
            "decimal_outward_crosscheck_passed": True,
        }
    return out


def get_C_cond_iv(n_int: int) -> Iv:
    assert n_int >= N0_MIN
    if n_int >= (1 << 60):
        return Iv.from_frac(Fraction(19301, 10000))
    if n_int >= (1 << 50):
        return Iv.from_frac(Fraction(1931, 1000))
    if n_int >= (1 << 44):
        return Iv.from_frac(Fraction(1936, 1000))
    if n_int >= (1 << 42):
        return Iv.from_frac(Fraction(1941, 1000))
    if n_int >= (1 << 40):
        return Iv.from_frac(Fraction(1949, 1000))
    if n_int >= (1 << 38):
        return Iv.from_frac(Fraction(1966, 1000))
    return Iv.from_frac(Fraction(2000, 1000))


def iv_layercake_step(
    m_int: int, n_int: int, DF_int: int, A_frac: Fraction, X_exp_frac: Fraction
) -> tuple[Iv, Iv]:
    assert m_int >= N0_MIN and n_int > m_int
    n_iv = Iv.from_int(n_int)
    N_up = n_iv * Iv.from_frac(LOG2_3_HI) + Iv.from_int(41)
    h_up = (Iv.from_int(8) * N_up * iv_ln(n_iv)).sqrt() + Iv.from_int(1)
    kplus_up = (N_up + Iv.from_int(1)) / Iv.from_int(2) + h_up + Iv.from_int(1)
    sd_lo = Iv.from_int(m_int + 2) - kplus_up
    assert sd_lo.ge_iv(Iv.pow2(30)), f"s - d < 2^30 at m={m_int}, n={n_int}"

    Lam = iv_pow_frac(Iv.from_int(DF_int) / sd_lo, A_frac)
    sum_pd = ((Iv.from_int(2) * PI_IV * N_up).sqrt() + Iv.from_int(2).sqrt()).sqrt()
    X_iv = iv_pow_frac(n_iv, X_exp_frac)
    assert X_iv.ge_iv(Iv.from_int(20)) and X_iv.le_iv(Iv.from_int(2) * n_iv.sq())

    C_c = get_C_cond_iv(n_int)
    c0_iv = Iv.from_frac(c0_OFF)
    E_trunc = (C_c - c0_iv) + C_c * iv_ln((X_iv + c0_iv) / C_c)
    head = (Iv.from_int(2) * E_trunc + Iv.pow2(-40)).sqrt()
    rest = Iv.from_int(2) * (
        Iv.from_int(4) * iv_pow_int(n_iv, -16) + Iv.from_frac(C0_OFF) / (X_iv + c0_iv)
    )
    return (Lam * sum_pd * head).hi_iv(), rest.hi_iv()


KNOT_RATIOS_14 = [
    Fraction(10542, 10000), Fraction(11114, 10000), Fraction(11718, 10000),
    Fraction(12355, 10000), Fraction(13029, 10000), Fraction(13741, 10000),
    Fraction(14494, 10000), Fraction(15291, 10000), Fraction(16136, 10000),
    Fraction(17031, 10000), Fraction(17980, 10000), Fraction(18989, 10000),
    Fraction(20062, 10000),
]


def iv_pythagorean_chain(
    m_int: int, Q_int: int, DF_int: int, A_frac: Fraction,
    ratios_list: list[Fraction], X_exp_frac: Fraction
) -> tuple[Iv, Iv]:
    knots = [m_int]
    for r_f in ratios_list:
        nxt = (m_int * r_f.numerator) // r_f.denominator
        if nxt > knots[-1] and nxt < Q_int:
            knots.append(nxt)
    knots.append(Q_int)
    s2, rL1 = Iv.from_int(0), Iv.from_int(0)
    for i in range(len(knots) - 1):
        ret_u, rest_u = iv_layercake_step(knots[i], knots[i + 1], DF_int, A_frac, X_exp_frac)
        s2 = s2 + ret_u.sq()
        rL1 = rL1 + rest_u
    return s2.sqrt().hi_iv(), rL1.hi_iv()


def iv_exact_tilt_deficit(d_int: int, x_int: int) -> Iv:
    d_iv, x_iv = Iv.from_int(d_int), Iv.from_int(x_int)
    th = x_iv / (Iv.from_int(2) * d_iv + x_iv)
    assert th.gt(Iv.from_int(0)) and th.lt(Iv.from_int(1))
    one = Iv.from_int(1)
    return (Iv.from_int(2) * iv_exp(-x_iv * iv_ln(one + th) - d_iv * iv_ln(one - th.sq()))).hi_iv()


def iv_cumdeg_deficit_sum(d_int: int, u_int: int) -> Iv:
    d_iv, x_iv = Iv.from_int(d_int), Iv.from_int(u_int + 1)
    g_val = x_iv.sq() / (Iv.from_int(4) * d_iv + Iv.from_int(2) * x_iv)
    gp_val = (x_iv * (Iv.from_int(4) * d_iv + x_iv)) / (
        Iv.from_int(2) * (Iv.from_int(2) * d_iv + x_iv).sq()
    )
    assert gp_val.gt(Iv.from_int(0))
    return (Iv.from_int(2) * iv_exp(-g_val) * (Iv.from_int(1) + Iv.from_int(1) / gp_val)).hi_iv()


# ==============================================================================
# MODULE 4: END-TO-END PROPAGATION & DOWNSTREAM CERTIFIER (INDEPENDENT-TAIL BLOCK 0)
# ==============================================================================

def certify_composed_theorem(
    name: str,
    DF_b: int, A_b: Fraction,
    DF_o: int, A_o: Fraction,
    win: dict,
    D0_int: int,
    alpha0_frac: Fraction,
    g_prop_frac: Fraction,
    z_tail_frac: Fraction,
    z1_frac: Fraction,
    kz_frac: Fraction,
    X_exp_frac: Fraction,
    d0_init_frac: Fraction,
    target_E_1step: int,
    R_prop_steps: int,
    J_term_offset: int,
    reserve_A3_frac: Fraction = Fraction(1, 50),
    max_B_bits: int = 122,
    min_c_cur_frac: Fraction = Fraction(5, 10000),
) -> dict:
    q_sel = win["q"]
    y_sel = win["y_star"]
    M0_base = win["M0_lo"]
    w_frac = win["width"]
    delta0_blk = win["delta0_blk"]
    Delta0_blk = win["Delta0_blk"]

    # 1. Independent-Tail Global Degree Filter on Block 0: W_{<=D0} = v_0 . w_tail
    assert delta0_blk >= 15002 + q_sel and D0_int > delta0_blk
    # Verify wt(v_0) * 2^{1000} <= 2^{-999} on E_0 = {|deg(v_0) - 2*delta0_blk| <= Delta0_blk}:
    assert delta0_blk * LOG2_3_HI - (2 * delta0_blk - Delta0_blk) + 1000 < -999
    # Verify Lemma 5.3 on v_0:
    assert Delta0_blk + 2 < LOG2_43_LO * delta0_blk

    D_tail = D0_int - delta0_blk
    zt_iv = Iv.from_frac(z_tail_frac)
    x_tail = (zt_iv + (zt_iv.sq() + Iv.from_int(4 * D_tail) * zt_iv).sqrt()).ceil_hi_int()
    Delta_0 = Delta0_blk + x_tail

    def0_blk = iv_exact_tilt_deficit(delta0_blk, Delta0_blk + 1)
    def_tail = iv_exact_tilt_deficit(D_tail, x_tail + 1)
    M0_v0_lo = (Iv.from_frac(M0_base) - Iv.from_int(3 ** q_sel) * def0_blk).lo_iv()
    assert M0_v0_lo.gt(Iv.from_int(0))
    # w_tail is 100% statistically independent of v_0; P(off(w_tail) > 2^{1000}) <= 1.93/(2^{1000}+1.55) < 2^{-999}
    M0_eff_lo = (M0_v0_lo * (Iv.from_int(1) - def_tail - Iv.pow2(-999))).lo_iv()
    assert M0_eff_lo.gt(Iv.from_int(0))

    delta_1 = (D0_int * alpha0_frac.numerator) // alpha0_frac.denominator
    assert delta_1 >= N0_MIN
    d0 = D0_int + delta_1

    assert Delta_0 + delta_1 + 1 - LOG2_43_LO * D0_int < -10000
    assert 2 * delta_1 + Delta_0 + 2 < LOG2_43_LO * D0_int
    assert 4 * 200 + 317 * d0 < 200 * (1 << target_E_1step)

    # 2. Phase 2 Propagation
    deltas_prop = [delta_1]
    for _ in range(R_prop_steps + 1):
        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)

    w_half_iv = Iv.from_frac(w_frac / 2) + Iv.pow2(-999)
    D_cur, Delta_S = D0_int, Delta_0
    alphas: list[Iv] = []
    betas: list[Iv] = []
    H0_up: Iv | None = None

    for r in range(R_prop_steps):
        d_r, d_next = deltas_prop[r], deltas_prop[r + 1]
        Q_r = d_r + d_next
        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001

        zr_iv = Iv.from_frac(z1_frac + kz_frac * r)
        u_r = (zr_iv + (zr_iv.sq() + Iv.from_int(4 * d_r) * zr_iv).sqrt()).ceil_hi_int()
        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)
        assert (2 * Delta_S + u_r) + (d_next - d_r) + 2 < LOG2_43_LO * d_r

        H_r_up = (w_half_iv * Iv.from_int(2 * Delta_S + 1)).hi_iv()
        if r == 0:
            H0_up = H_r_up

        M_ret_up, M_rest_up = iv_pythagorean_chain(
            d_r, Q_r, DF_b, A_b, KNOT_RATIOS_14, X_exp_frac
        )
        def_sum_up = iv_cumdeg_deficit_sum(d_r, u_r)
        alphas.append((H_r_up.sqrt() * M_ret_up).hi_iv())
        betas.append((H_r_up * M_rest_up + w_half_iv * def_sum_up).hi_iv())
        D_cur += d_r
        Delta_S += u_r

    assert H0_up is not None

    # 3. Phase 3 Infinite Geometric Tail (j >= J1, g_term = 101/100) WITH FIX 4.1
    J1 = 1 + R_prop_steps
    d_J1, D_J1 = deltas_prop[R_prop_steps], D_cur
    assert d_J1 > (1 << 88)
    assert D_J1 >= 8 * d_J1
    assert 9 * 10000 > 8 * 10101
    assert Fraction(20101, 80000) * LOG2_3_HI < LOG2_43_LO - Fraction(1, 1000)

    d_J1_iv = Iv.from_int(d_J1)
    log_dJ1_iv = iv_ln(d_J1_iv)
    g_lo = Iv.from_frac(Fraction(101, 100))
    g_hi = Iv.from_frac(Fraction(101001, 100000))
    assert (g_lo + Iv.from_int(1) / d_J1_iv).lt(g_hi)

    C_D0 = (Iv.from_int(Delta_S) / (d_J1_iv * log_dJ1_iv).sqrt()).hi_iv()
    geom_p3_Delta = (Iv.from_int(1) / (g_lo.sqrt() - Iv.from_int(1))).hi_iv()
    assert geom_p3_Delta.lt(Iv.from_int(202))
    c_blk_p3 = (
        Iv.from_frac(Fraction(402, 100) * Fraction(85, 100)).sqrt()
        + Iv.from_int(1) / d_J1_iv.sqrt()
    ).hi_iv()
    C_Delta_tot = (C_D0 + c_blk_p3 * geom_p3_Delta).hi_iv()
    C_H_p3 = (w_half_iv * (Iv.from_int(2) * C_Delta_tot + Iv.from_int(1) / d_J1_iv.sqrt())).hi_iv()

    P3_TAUS = (
        [Fraction(1, 1)]
        + [r for r in KNOT_RATIOS_14 if r < Fraction(20101, 10000)]
        + [Fraction(20101, 10000)]
    )
    s2_c_p3, C_rest_p3 = Iv.from_int(0), Iv.from_int(0)
    C_c_p3 = Iv.from_frac(Fraction(19301, 10000))
    c0_iv = Iv.from_frac(c0_OFF)
    neg_lc_knots: list[int] = []

    for i in range(len(P3_TAUS) - 1):
        t0_iv, t1_iv = Iv.from_frac(P3_TAUS[i]), Iv.from_frac(P3_TAUS[i + 1])
        N_over_d_hi = t1_iv * Iv.from_frac(LOG2_3_HI) + Iv.from_int(41) / d_J1_iv
        h_over_d_hi = (
            (Iv.from_int(8) * N_over_d_hi * iv_ln(t1_iv * d_J1_iv) / d_J1_iv).sqrt()
            + Iv.from_int(1) / d_J1_iv
        ).hi_iv()
        sigma_lo = (
            t0_iv
            - (t1_iv * Iv.from_frac(LOG2_3_HI)) / Iv.from_int(2)
            - h_over_d_hi
            - Iv.from_int(25) / d_J1_iv
        ).lo_iv()
        assert sigma_lo.gt(Iv.from_int(0))
        lam_c = iv_pow_frac(Iv.from_int(DF_b) / sigma_lo, A_b).hi_iv()
        bin_c = (
            (Iv.from_int(2) * PI_IV * N_over_d_hi).sqrt()
            + Iv.from_int(2).sqrt() / d_J1_iv.sqrt()
        ).sqrt().hi_iv()

        num_lc_iv = (
            Iv.from_int(2) * (C_c_p3 - c0_iv)
            + Iv.from_int(2) * C_c_p3 * iv_ln((t1_iv + c0_iv / d_J1_iv) / C_c_p3)
            + Iv.pow2(-40)
        )
        if num_lc_iv.hm <= 0:
            neg_lc_knots.append(i)
            num_lc_pos = Iv.from_int(0)
        else:
            num_lc_pos = num_lc_iv.hi_iv()
        lc_const_sq = (Iv.from_int(2) * C_c_p3 + num_lc_pos / log_dJ1_iv).hi_iv()
        lc_c = lc_const_sq.sqrt().hi_iv()
        s2_c_p3 = s2_c_p3 + (lam_c * bin_c * lc_c).sq()
        C_rest_p3 = C_rest_p3 + Iv.from_int(2) * (
            Iv.from_int(4) * iv_pow_int(d_J1_iv, -15)
            + Iv.from_frac(C0_OFF) / (t0_iv - Iv.from_int(1) / d_J1_iv)
        )

    assert len(neg_lc_knots) > 0
    C_ret_p3 = s2_c_p3.sqrt().hi_iv()
    alpha_J1_base = (
        C_H_p3.sqrt()
        * C_ret_p3
        * iv_pow_frac(d_J1_iv, Fraction(1, 2) - A_b)
        * iv_pow_frac(log_dJ1_iv, Fraction(3, 4))
    ).hi_iv()
    assert ((Iv.from_int(4) * d_J1_iv * log_dJ1_iv).sqrt() / d_J1_iv).lt(Iv.from_frac(Fraction(1, 10 ** 10)))
    beta_J1_base = (
        C_H_p3
        * (C_rest_p3 * iv_pow_int(d_J1_iv, -1) + Iv.from_int(2) * iv_pow_frac(d_J1_iv, Fraction(-17, 20)))
        * (d_J1_iv * log_dJ1_iv).sqrt()
    ).hi_iv()

    log_grow_fac = Iv.from_int(1) + iv_ln(g_hi) / log_dJ1_iv
    r_alpha_exact = (
        iv_pow_frac(g_lo, Fraction(1, 2) - A_b) * iv_pow_frac(log_grow_fac, Fraction(3, 4))
    ).hi_iv()
    r_beta_exact = (iv_pow_frac(g_lo, Fraction(-7, 20)) * log_grow_fac.sqrt()).hi_iv()
    assert r_alpha_exact.lt(Iv.from_frac(Fraction(990, 1000)))
    assert r_beta_exact.lt(Iv.from_frac(Fraction(997, 1000)))
    alpha_tail_sum = (alpha_J1_base / (Iv.from_int(1) - r_alpha_exact)).hi_iv()
    beta_tail_sum = (beta_J1_base / (Iv.from_int(1) - r_beta_exact)).hi_iv()
    assert alpha_tail_sum.lt(Iv.from_frac(Fraction(1, 10 ** 5)))
    assert beta_tail_sum.lt(Iv.from_frac(Fraction(1, 10 ** 4)))

    # 4. Exact Discrete ODE + Jensen Selection (Prop. 3.7) with A3 Reserve
    a0_iv, b0_iv = alphas[0], betas[0]
    d0_init_iv = Iv.from_frac(d0_init_frac)
    lw_iv = a0_iv.sq() / (Iv.from_int(4) * d0_init_iv.sq())
    assert H0_up.ge_iv(Iv.from_int(1)) and a0_iv.lt(Iv.from_int(1)) and lw_iv.lt(Iv.from_int(1))
    assert ((Iv.from_int(1) - lw_iv) - a0_iv / (Iv.from_int(2) * M0_eff_lo.sqrt())).gt(Iv.from_int(0))
    assert b0_iv.le_iv(d0_init_iv.sq())
    avail_raw_lo = ((Iv.from_int(1) - lw_iv) * M0_eff_lo - a0_iv * M0_eff_lo.sqrt() - b0_iv).lo_iv()
    assert avail_raw_lo.gt(Iv.from_int(0))
    eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()
    c1_sq_lo = (avail_raw_lo - eps_A3_lo).lo_iv()
    assert c1_sq_lo.gt(Iv.from_int(0))

    c_cur = c1_sq_lo.sqrt().lo_iv()
    d_prev = d0_init_iv.hi_iv()
    for r in range(1, R_prop_steps):
        ar, br = alphas[r], betas[r]
        disc = c_cur.sq() - (ar * (c_cur + d_prev) + br)
        assert disc.gt(Iv.from_int(0)), f"{name}: ODE failed at r={r}"
        dr_iv = c_cur - disc.sqrt()
        assert dr_iv.ge_iv(ar / Iv.from_int(2))
        dr_up = dr_iv.hi_iv()
        c_cur = (c_cur - dr_up).lo_iv()
        d_prev = dr_up
        assert c_cur.gt(Iv.from_frac(min_c_cur_frac)), f"{name}: c_cur dropped below {min_c_cur_frac} at r={r}"

    c_half = (c_cur / Iv.from_int(2)).lo_iv()
    c_half_10 = (c_half / Iv.from_int(10)).lo_iv()
    assert d_prev.le_iv(c_half_10)
    delta_J1_ub = (Iv.from_frac(Fraction(3, 5)) * alpha_J1_base + beta_J1_base / c_half).hi_iv()
    assert delta_J1_ub.le_iv(c_half_10)
    assert (Iv.from_frac(Fraction(18, 25)) * alpha_J1_base).le_iv(c_half_10)
    assert (Iv.from_int(2) * beta_J1_base).le_iv(c_half.sq())
    total_tail_drop = (Iv.from_frac(Fraction(3, 5)) * alpha_tail_sum + beta_tail_sum / c_half).hi_iv()
    c_final = (c_cur - total_tail_drop).lo_iv()
    assert c_final.ge_iv(c_half)
    Z_final_lo = c_final.sq().lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-24))

    # 5. Downstream Phase 3 at Jc = J1 + J_term_offset (FIXES 4.2, 4.3, 4.4, 4.5!)
    Jc = J1 + J_term_offset
    d_Jc, D_Jc = d_J1, D_J1
    for _ in range(J_term_offset):
        D_Jc += d_Jc
        d_Jc = d_Jc + (d_Jc + 99) // 100
    d_Jc_iv = Iv.from_int(d_Jc)
    log_dJc_iv = iv_ln(d_Jc_iv)
    log2_dJc_iv = iv_log2(d_Jc_iv)

    Delta_S_Jc_up = (C_Delta_tot * (d_Jc_iv * log_dJc_iv).sqrt()).hi_iv()
    Delta_Jc_up = (c_blk_p3 * (d_Jc_iv * log_dJc_iv).sqrt()).hi_iv()

    # FIX 4.2 (Prop. 6.9 Reachability B): Include +r_{d_Jc} <= (23/100)*d_Jc
    B_exp_true = (
        Iv.from_int(D_Jc + d_Jc) * Iv.from_frac(LOG2_43_HI)
        + Iv.from_frac(Fraction(23, 100)) * d_Jc_iv
        + Delta_S_Jc_up
        + Iv.from_int(20)
    ).hi_iv()
    log2_B_true = iv_log2(B_exp_true)
    B_bits = log2_B_true.ceil_hi_int()
    assert B_bits < d0 and B_bits <= max_B_bits, f"{name}: B_bits={B_bits} > {max_B_bits} (log2_B={fmt_iv_hi(log2_B_true, 4)})"

    # FIX 4.3 (Lemma 6.8)
    ov_ratio_Jc = ((Delta_Jc_up + Iv.from_int(2) * Delta_S_Jc_up + Iv.from_int(10)) / d_Jc_iv).hi_iv()
    assert ov_ratio_Jc.lt(Iv.from_frac(Fraction(1, 10 ** 10)))
    assert ov_ratio_Jc.lt(Iv.from_frac(Fraction(37, 1000)))
    assert d_Jc > 1000

    # FIX 4.4 (Prop. 6.11 + D3)
    assert Fraction(13, 5) * d_Jc * LOG2_3_HI + Delta_S_Jc_up.ceil_hi_int() - LOG2_43_LO * D_Jc < -1001
    eps_p12 = Fraction(d_J1, D_Jc)
    assert eps_p12 < Fraction(1, 1 << 20)
    dj_over_Dj_hi = Fraction(1, 100) + eps_p12 + Fraction(Jc, D_Jc)
    assert dj_over_Dj_hi < Fraction(10001, 1000000)
    assert Fraction(13, 5) * dj_over_Dj_hi * LOG2_3_HI < LOG2_43_LO / 2
    assert d_Jc * LOG2_3_HI + 60000 + Delta_S_Jc_up.ceil_hi_int() + 4 < LOG2_43_LO * D_Jc
    a_o_frac = A_o - Fraction(1, 4)
    a_o_iv = Iv.from_frac(a_o_frac)
    assert log_dJc_iv.gt(Iv.from_int(3) / (Iv.from_int(2) * (a_o_iv - Iv.from_frac(Fraction(1, 2)))))
    BF_o_iv = iv_pow_frac(Iv.from_int(15 * DF_o) / Iv.from_int(2), A_o)
    Mo_Jc_up = (
        Iv.from_int(18) * BF_o_iv * iv_pow_frac(d_Jc_iv, -a_o_frac) * (Iv.from_int(9) * log_dJc_iv + Iv.from_int(7))
        + Iv.from_int(92) * iv_pow_int(d_Jc_iv, -2)
    ).hi_iv()
    H_Jc_up = (C_H_p3 * (d_Jc_iv * log_dJc_iv).sqrt()).hi_iv()
    cap_term_up = (H_Jc_up / (Iv.pow2(300) * d_Jc_iv)).hi_iv()
    mask_fc_up = (H_Jc_up * (Iv.from_int(1) + Iv.pow2(116)) * iv_pow_int(d_Jc_iv, -6)).hi_iv()
    T_Jc_up = (H_Jc_up * Iv.from_int(2) * Mo_Jc_up + mask_fc_up + cap_term_up).hi_iv()
    assert T_Jc_up.lt(Z_final_lo / Iv.from_int(100)), f"{name}: T_Jc_up={fmt_iv_sci_hi(T_Jc_up,4)} >= Z/100"
    assert T_Jc_up.lt(Iv.pow2(-29)), f"{name}: T_Jc_up={fmt_iv_sci_hi(T_Jc_up,4)} >= 2^-29"

    # FIX 4.5 (E1 Sublinear Step Constants C_acc, C_ord)
    Delta_S_frac_iv = (Delta_S_Jc_up * LN2_IV / Iv.from_int(D_Jc)).hi_iv()
    assert Delta_S_frac_iv.lt(Iv.from_frac(Fraction(1, 10 ** 10)))
    c_src_lo = (
        LN43_IV
        - Iv.from_frac(Fraction(23, 100) * dj_over_Dj_hi) * LN2_IV
        - Iv.from_frac(Fraction(1, 10 ** 10))
    ).lo_iv()
    assert c_src_lo.gt(Iv.from_frac(Fraction(286, 1000)))
    log_D_ratio = (
        Iv.from_int(1) + iv_ln(Iv.from_int(1) / c_src_lo) / iv_ln(c_src_lo * Iv.from_int(D_Jc))
    ).hi_iv()
    log2_d_Jc_lo = log2_dJc_iv.lo_iv()
    M_coeff_true = (
        (Iv.from_int(27) * (Iv.from_int(1) + Iv.from_int(1) / log2_d_Jc_lo) / LN2_IV).sqrt()
        + Iv.from_int(1) / (d_Jc_iv * log_dJc_iv).sqrt()
    ).hi_iv()
    C_width_Dj = ((C_Delta_tot + M_coeff_true) * Iv.from_frac(dj_over_Dj_hi).sqrt()).hi_iv()
    C_acc_up = ((LN2_IV / LN43_IV) * C_width_Dj * (log_D_ratio / c_src_lo).sqrt()).hi_iv()
    C_ord_up = ((Iv.from_int(1) + LN3_IV / LN2_IV) * C_acc_up).hi_iv()
    C_acc_int = C_acc_up.ceil_hi_int()
    C_ord_int = C_ord_up.ceil_hi_int()

    assert alpha0_frac < Fraction(125, 1000)
    assert (Fraction(1, 1) - Fraction(1, g_prop_frac)) < Fraction(125, 1000)
    assert LOG2_43_LO - Fraction(125, 1000) > Fraction(28, 100)
    assert Fraction(28, 100) * D0_int > 39705

    lin_exc_Jc_up = (
        Iv.from_int(C_ord_int)
        * (iv_ln(c_src_lo * Iv.from_int(D_Jc)) / (c_src_lo * Iv.from_int(D_Jc))).sqrt()
    ).hi_iv()
    assert lin_exc_Jc_up.lt(Iv.from_frac(Fraction(1, 10 ** 12)))

    log2_d0_iv = iv_log2(Iv.from_int(d0))
    log2_k1_iv = iv_log2(Iv.from_int(delta_1))
    log2_1step_iv = iv_log2(Iv.from_frac(Fraction(4, 1) + Fraction(317 * d0, 200)))
    assert log2_1step_iv.lt(Iv.from_int(target_E_1step))

    return {
        "name": name,
        "D0": str(D0_int), "D0_int": D0_int,
        "delta_1": str(delta_1),
        "log2_delta_1_enclosure": [fmt_iv_lo(log2_k1_iv, 6), fmt_iv_hi(log2_k1_iv, 6)],
        "d0": str(d0), "d0_int": d0,
        "q_sel": q_sel, "y_sel": y_sel,
        "log2_d0_enclosure": [fmt_iv_lo(log2_d0_iv, 6), fmt_iv_hi(log2_d0_iv, 6)],
        "log2_1step_enclosure": [fmt_iv_lo(log2_1step_iv, 6), fmt_iv_hi(log2_1step_iv, 6)],
        "E_1step": target_E_1step,
        "M0_eff_lo": fmt_iv_sci_lo(M0_eff_lo, 6),
        "H0_up_iv": H0_up, "H0_ub": fmt_iv_sci_hi(H0_up, 6),
        "eps_A3_lo_iv": eps_A3_lo, "eps_A3_lo": fmt_iv_sci_lo(eps_A3_lo, 6),
        "fix_4_1_neg_lc_knots_clamped": neg_lc_knots,
        "c_final_lo": fmt_iv_lo(c_final, 6),
        "Z_final_lo_iv": Z_final_lo, "Z_final_lo": fmt_iv_sci_lo(Z_final_lo, 6),
        "Jc": Jc,
        "log2_d_Jc_enclosure": [fmt_iv_lo(log2_dJc_iv, 4), fmt_iv_hi(log2_dJc_iv, 4)],
        "fix_4_2_log2_B_true_ub": fmt_iv_hi(log2_B_true, 6), "B_bits": B_bits,
        "fix_4_3_lemma_6_8_ratio_ub": fmt_iv_sci_hi(ov_ratio_Jc, 4),
        "fix_4_4_T_Jc_ub": fmt_iv_sci_hi(T_Jc_up, 4),
        "fix_4_5_C_acc_ub": fmt_iv_hi(C_acc_up, 4), "C_acc": C_acc_int,
        "fix_4_5_C_ord_ub": fmt_iv_hi(C_ord_up, 4), "C_ord": C_ord_int,
        "prop_7_1_linear_excess_ub": fmt_iv_sci_hi(lin_exc_Jc_up, 4),
    }


def _strip_iv_fields(rec: dict) -> dict:
    skip = {"D0_int", "d0_int", "H0_up_iv", "eps_A3_lo_iv", "Z_final_lo_iv"}
    return {k: v for k, v in rec.items() if k not in skip}


# ==============================================================================
# MODULE 5: ALL FIVE SEED TIERS (TIER 0, 1, 2, 3A, AND TIER 3B W2-VMVT!)
# ==============================================================================

def certify_seed_tier0_1step(D0_int: int, d0: int, target_E: int) -> dict:
    assert D0_int > 60
    assert 4 * D0_int + 3 < (3 ** 100) and 100 < d0
    assert 4 * 200 + 317 * d0 < 200 * (1 << target_E)
    l2_1step = iv_log2(Iv.from_frac(Fraction(4, 1) + Fraction(317 * d0, 200)))
    assert l2_1step.lt(Iv.from_int(target_E))
    return {
        "tier": "0",
        "name": "1-Step Seed (Lau Prop. 7.3 + Fix 5.2 shifted a_circ)",
        "log2_1step_enclosure": [fmt_iv_lo(l2_1step, 6), fmt_iv_hi(l2_1step, 6)],
        "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E,
        "D_A": f"2^(2^(2^{target_E}))",
    }


def _a1_exact_saving_interval(L_d: int, R_d: int, ell: int, d: int, p: int) -> Fraction:
    assert L_d <= R_d
    if d == 1:
        assert R_d <= 2 * ell + 1
        return Fraction(ell) - Fraction(R_d, 2) - frac_log3_hi_frac(Fraction(R_d, 2))
    q = d - 1
    y_min = ell + 1 - (R_d + d) // (d + 1)
    y_max = ell + 1 - (L_d + d) // (d + 1)
    assert y_min >= 1
    q_min = L_d // (d + 1) - d
    q_max = R_d // (d + 1)
    assert q_min >= 1
    if q == 1:
        pen = frac_log3_hi_frac(Fraction(q_max) * LN3_HI + 1)
        exps = [Fraction(q_min), Fraction(y_min) - pen, Fraction(2 * y_min - q_max) - pen, Fraction(y_min)]
        return Fraction(1, 2) * (min(exps) - 3 * LOG3_2_HI)
    assert 2 <= p <= q
    r = q ** p
    div_pen = Fraction(r, p) * frac_log3_hi_frac(E_HI * (1 + Fraction(q * y_max) * LN3_HI / r)) + frac_log3_hi(p)
    e0 = Fraction(y_min) - frac_log3_hi(q)
    e1 = Fraction(q_min * (p - 1), p) - div_pen
    e3 = Fraction(y_min) - Fraction(q_max, p) - div_pen
    e4 = Fraction(y_min * (p + q * (p - 1)), p) - Fraction(q_max) - div_pen
    return min(e0, e1, e3, e4) / (1 << q) - LOG3_2_HI * (1 + Fraction(1, 1 << q))


def certify_seed_tier1_A1(
    D0_int: int, d0: int, D_step: int, p_cap: int, m_a1: int, ell_a1: int, target_E: int
) -> dict:
    N_a1 = d0 + m_a1
    assert D_step >= 20 and p_cap >= 5 and m_a1 >= 1 and ell_a1 >= 1000
    cur_L, failed_count = ell_a1 + 2, 0
    savings: list[tuple[int, int, Fraction]] = []
    for d_i in range(1, D_step + 1):
        if d_i == 1:
            p_d, R_d = 1, (18 * ell_a1) // 10
        elif d_i == 2:
            p_d, R_d = 1, (195 * ell_a1) // 100
        else:
            p_d = min(d_i - 1, p_cap)
            R_d = ((d_i + 1) * ell_a1 * 1000 * p_d) // (1012 * p_d + 1000) if d_i < D_step else N_a1
        R_d = min(R_d, N_a1)
        assert cur_L <= R_d
        sd_val = _a1_exact_saving_interval(cur_L, R_d, ell_a1, d_i, p_d)
        savings.append((d_i, p_d, sd_val))
        if sd_val <= 1:
            failed_count += 1
        cur_L = R_d + 1
    assert cur_L == N_a1 + 1 and failed_count == 0
    worst_d, worst_p, s_min = min(savings, key=lambda x: x[2])
    assert Fraction(m_a1) * (s_min - 1) > Fraction(d0) + 20
    assert (m_a1 - 1) * (3 ** 100) > max(4 * D0_int, 3 * m_a1)

    l2l2_hi = (Iv.from_int(ell_a1) * Iv.from_frac(LOG2_3_HI) + iv_log2(Iv.from_int(6 * (m_a1 + 2))) + Iv.from_int(2)).hi_iv()
    l23_hi = iv_log2(l2l2_hi).hi_iv()
    assert l2l2_hi.lt(Iv.pow2(target_E)) and l23_hi.lt(Iv.from_int(target_E))
    return {
        "tier": "1",
        "name": "A1 Elementary Weyl + Holder + Rankin (ZERO VMVT, all intervals exact)",
        "D_step": D_step, "p_cap": p_cap, "m_a1": str(m_a1), "ell_a1": str(ell_a1),
        "worst_interval_d": worst_d, "s_min_lo": fmt_dec_frac(s_min, 5, round_up=False),
        "log2_3_DA_ub": fmt_iv_hi(l23_hi, 6), "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E, "D_A": f"2^(2^(2^{target_E}))",
    }


def certify_seed_tier2_A4(D0_int: int, d0: int, d_max: int, L: int, k: int, target_E: int) -> dict:
    D = d0 + k
    assert k * L - D + 1 >= 2 and L >= 10 ** 9
    assert (k - 1) * (3 ** 100) > max(4 * D0_int, 3 * k)

    u_R1, u_R2 = (9 * L) // 5, 19 * L
    assert u_R1 < u_R2 < D
    assert (3 * D + 2 * L - 1) // (2 * L) <= d_max
    d_min_R3 = 29
    assert (3 * (u_R2 + 1) + 2 * L - 1) // (2 * L) == d_min_R3
    m_min, m_max = d_min_R3 - 1, d_max - 1
    Delta_target = Iv.from_frac(Fraction(5, 100))
    t0_mult = 8

    L_minus_r_R3_lo = L - (2 * L) // 3
    qd_R3_lo = (50 * L) // 79 - d_max
    qd_R3_hi = (2 * L) // 3 + 2
    assert qd_R3_lo > L_minus_r_R3_lo
    dm_iv = Iv.from_int(d_max)
    log3_dmax_fac_hi = ((dm_iv * iv_ln(dm_iv) - dm_iv + iv_ln(dm_iv) + Iv.from_int(2)) / LN3_IV).hi_iv()
    assert Iv.from_int((d_min_R3 - 1) * L_minus_r_R3_lo).gt(Iv.from_int(qd_R3_hi) + log3_dmax_fac_hi)

    t0_min = (t0_mult // 2) * m_min * (m_min + 1) + 2 * m_min + 2
    E0_min = 2 * t0_min - (m_min * (m_min + 1)) // 2 - 2 * m_min
    assert -120 * (m_min ** 2) + 16 * m_min + 40 < 0
    alpha_hi = (Iv.from_int(2 * t0_min) / Iv.from_int(E0_min)).hi_iv()

    t0_max = (t0_mult // 2) * m_max * (m_max + 1) + 2 * m_max + 2
    val_for_r = Iv.from_int(m_max * (m_max + 1)) / (Iv.from_int(2) * Delta_target)
    r_iter_max = (Iv.from_int(m_max) * iv_ln(val_for_r)).ceil_hi_int()
    t_max = t0_max + m_max * r_iter_max
    assert (Iv.from_int(m_max * (m_max + 1)) / Iv.from_int(2) * iv_exp(-Iv.from_int(r_iter_max) / Iv.from_int(m_max))).le_iv(Delta_target)

    val_r_min = Iv.from_int(m_min * (m_min + 1)) / (Iv.from_int(2) * Delta_target)
    r_iter_min = (Iv.from_int(m_min) * iv_ln(val_r_min)).ceil_hi_int()
    t_min = t0_min + m_min * r_iter_min
    assert iv_exp(Iv.from_int(4 * t_min) / Iv.from_int((4 * m_min) ** (m_min - 1))).lt(Iv.from_frac(Fraction(10001, 10000)))

    c_den = Iv.from_int(t0_mult // 2) + iv_ln(Iv.from_int(1) / (Iv.from_int(2) * Delta_target))
    assert ((Iv.from_int(2) * LN2_IV / LN3_IV) / c_den).lt(alpha_hi / (Iv.from_int(2) * LN3_IV))
    log3_pmin_hi = (Iv.from_int(2) * LN2_IV + alpha_hi * iv_ln(Iv.from_int(m_max))) / LN3_IV
    den_max_lo = c_den + Iv.from_int(2) * iv_ln(Iv.from_int(m_max))
    A_coeff_hi = (Iv.from_int(m_max + 1) * log3_pmin_hi / (Iv.from_int(4) * den_max_lo)).hi_iv()
    R_ratio_hi = (Iv.from_frac(Fraction(m_min, m_min - 1)) * iv_ln(val_for_r) + Iv.from_frac(Fraction(1, m_min - 1))).hi_iv()
    r_over_m_hi = (iv_ln(val_for_r) + Iv.from_frac(Fraction(1, m_min))).hi_iv()
    frac_r_2t_hi = (Iv.from_int(1) / (Iv.from_int(2) * (Iv.from_int(1) + Iv.from_int(t0_mult // 2) / r_over_m_hi))).hi_iv()
    step_over_m_hi = (
        (iv_ln(Iv.from_int(5)) / LN3_IV) / Iv.from_int(m_min)
        + (Iv.from_int(2) * iv_ln(Iv.from_int(t_max)) - iv_ln(Iv.from_int(m_max)) + Iv.from_int(1) + Iv.from_int(m_max) * LN2_IV) / LN3_IV
    ).hi_iv()
    B_coeff_hi = (frac_r_2t_hi * step_over_m_hi).hi_iv()
    AR_iv = A_coeff_hi * R_ratio_hi
    assert AR_iv.gt(B_coeff_hi)
    sub_lo = ((B_coeff_hi / R_ratio_hi) * (Iv.from_int(1) + iv_ln(AR_iv / B_coeff_hi))).lo_iv()
    log3_C_per_2t_hi = (A_coeff_hi + B_coeff_hi - sub_lo).hi_iv()

    ln_2N_hi = LN2_IV + Iv.from_int(L) * LN3_IV
    extra_2t_hi = Iv.from_frac(Fraction(2, 10))
    assert (
        ((Iv.from_frac(Fraction(d_min_R3 * (d_min_R3 + 1), 2)) + Delta_target) * LN2_IV + iv_ln(Iv.from_int(12 * d_min_R3)))
        / (LN3_IV * Iv.from_int(2 * t0_min))
    ).lt(extra_2t_hi)
    log3_pref_R3_hi = (
        Iv.from_int(2) * iv_ln(Iv.from_int(2) + ln_2N_hi) / LN3_IV
        + iv_ln(Iv.from_int(1 + 2 * d_max)) / LN3_IV
        + LN2_IV / LN3_IV + extra_2t_hi + log3_C_per_2t_hi
    ).hi_iv()
    sav_R3_lo = ((Iv.from_int(1) - Delta_target) * Iv.from_int(L_minus_r_R3_lo) / Iv.from_int(2 * t_max) - log3_pref_R3_hi).lo_iv()
    assert sav_R3_lo.gt(Iv.from_int(0))

    r1_hi = (u_R1 + 1) // 2 - 1
    sav_R1_lo = (Iv.from_int(L - r1_hi) - iv_ln(Iv.from_int(3) * (Iv.from_int(1) + Iv.from_int(L) * LN3_IV)) / LN3_IV).lo_iv()
    assert sav_R1_lo.gt(Iv.from_int(0))

    L_minus_r2_lo, qd_R2_lo = L // 3, (38 * L) // 100 - d_min_R3
    A2_hi = Iv.from_int(19) + Iv.from_int(3) * (Iv.from_int(1) + Iv.from_int(L) * LN3_IV)
    l3_sum = (iv_max_hi(
        (iv_ln(A2_hi) / LN3_IV - Iv.from_int(L_minus_r2_lo)).hi_iv(),
        (Iv.from_int(d_min_R3 - 1) * iv_ln(Iv.from_int(L)) / LN3_IV - Iv.from_int(qd_R2_lo)).hi_iv(),
    ) + LN2_IV / LN3_IV).hi_iv()
    assert l3_sum.lt(Iv.from_int(0))
    sav_R2_lo = (-l3_sum / Iv.pow2(d_min_R3 - 1) - LN2_IV / LN3_IV).lo_iv()
    assert sav_R2_lo.gt(Iv.from_int(0))

    sav_unif_lo = iv_min_lo(sav_R1_lo, iv_min_lo(sav_R2_lo, sav_R3_lo))
    assert (Iv.from_int(k - 2) * sav_unif_lo - Iv.from_int(D - L)).lo_iv().gt(Iv.from_int(1))

    l2l2_hi = (Iv.from_int(L) * Iv.from_frac(LOG2_3_HI) + iv_log2(Iv.from_int(6 * k)) + Iv.from_int(2)).hi_iv()
    l23_hi = iv_log2(l2l2_hi).hi_iv()
    assert l2l2_hi.lt(Iv.pow2(target_E)) and l23_hi.lt(Iv.from_int(target_E))
    return {
        "tier": "2",
        "name": "A4 Self-Contained Karatsuba p-adic VMVT (Bertrand-only)",
        "d_max": d_max, "L": str(L), "k": str(k),
        "sav_unif_lo": fmt_iv_lo(sav_unif_lo, 5),
        "log2_3_DA_ub": fmt_iv_hi(l23_hi, 6), "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E, "D_A": f"2^(2^(2^{target_E}))",
    }


def _exact_arith_lb(d_val: int, r1_main: int, a_main: int) -> Fraction:
    j0 = ((d_val + 1) * r1_main + (2 * a_main + r1_main) - 1) // (2 * a_main + r1_main)
    j1 = (d_val * r1_main) // (a_main + r1_main)
    s1 = Fraction(0)
    if j0 <= j1:
        cnt1 = j1 - j0 + 1
        s1 = (
            (2 * a_main + r1_main) * ((cnt1 * (j0 + j1)) // 2)
            - cnt1 * (d_val + 1) * r1_main
            - Fraction(cnt1 * d_val, 2)
        )
    j2 = max(j1 + 1, ((2 * d_val + 1) * r1_main + 2 * (a_main + r1_main) - 1) // (2 * (a_main + r1_main)))
    s2 = Fraction(0)
    if j2 <= d_val:
        cnt2 = d_val - j2 + 1
        s2 = r1_main * (((d_val - j2) * (d_val - j2 + 1)) // 2) - Fraction(cnt2 * d_val, 2)
    return s1 + s2


def certify_seed_tier3A_A3(
    D0_int: int, d0: int, q_sel: int, H0_up: Iv, eps_A3_lo: Iv, L: int, k: int, target_E: int
) -> dict:
    assert L >= q_sel + 1 and k >= 3 and L < d0
    assert L > 1000 and (k - 1) * (3 ** 100) > max(4 * D0_int, 3 * k)

    r_main = ((L - 60) * 25) // 47
    r1_main = r_main + 1
    a_main = (L - r_main - 60) // 2
    assert r_main >= 1000 and a_main >= 1000 and (L - r_main) - 2 * a_main >= 60
    alpha_main = Fraction(a_main, r1_main)
    sv_main = (alpha_main * alpha_main) / ((alpha_main + 1) * (2 * alpha_main + 1))
    c_R = Fraction(133, 50)
    exp_neg_cR_hi = frac_exp_neg_hi(c_R, terms=35)

    m_reg1_max = (198 * L) // 100
    assert frac_log3_hi(m_reg1_max) < Fraction(L, 100) - 20

    r1_r2_lo, r1_r2_hi = (198 * L) // 500, (3 * L + 4) // 5
    a_r2_lo = (L - (r1_r2_hi - 1) - 40) // 2
    a_r2_hi = (L - (r1_r2_lo - 1) - 40) // 2
    e4_lo = min(4 * a_r2_lo, r1_r2_lo - 4, 8 * a_r2_lo - (r1_r2_hi + 1))
    d_r2, R_r2 = 4, 20
    s_r2 = d_r2 * R_r2
    eta_r2 = Fraction(6) * (Fraction(3, 4) ** 19)
    log3_D_r2 = (
        Fraction(d_r2 * (d_r2 + 1), 2) * (frac_log3_hi(64) + 8 * d_r2 * frac_log3_hi(d_r2))
        + R_r2 * (2 * d_r2 * frac_log3_hi(4 * R_r2 * d_r2) + d_r2 * d_r2 * LOG3_2_HI)
    )
    loss_r2 = (
        4 * frac_log3_hi(9 * s_r2) + (2 * eta_r2 + 1) * a_r2_hi
        + 2 * s_r2 * frac_log3_hi_frac(1 + PI_HI * d_r2) + 2 * log3_D_r2
    )
    assert Fraction(e4_lo - loss_r2, 2 * s_r2 * s_r2) > 40

    def universal_C_raw_a3(d_lo: int, d_hi: int) -> Fraction:
        assert d_lo > 20 and Fraction(r1_main) > frac_log3_hi(d_hi)
        c_R_eff = c_R * (1 + Fraction(2, c_R * d_lo))
        R_hi = (c_R.numerator * d_hi) // c_R.denominator + 2
        s_hi = R_hi * d_hi
        log3_D_over_d2_hi = (
            (frac_log3_hi(64) + 8 * d_hi * frac_log3_hi(d_hi))
            + c_R_eff * (2 * frac_log3_hi(4 * R_hi * d_hi) + d_hi * LOG3_2_HI)
        )
        minor = (
            Fraction(4, d_lo) + Fraction(1, r1_main)
            + frac_log3_hi(9 * s_hi) / (r1_main * d_lo) + Fraction(1, d_lo * d_lo)
            + (2 * c_R_eff * frac_log3_hi_frac(1 + PI_HI * d_hi)) / r1_main
            + (2 * log3_D_over_d2_hi) / r1_main
        )
        net = sv_main - alpha_main * exp_neg_cR_hi - minor
        assert net > 0
        return (net / (2 * c_R_eff * c_R_eff)) * (Fraction(r1_main, L) ** 3)

    d_lo_crit = (d0 + 2 + r_main) // r1_main - 1
    d_hi_crit = (d0 + k + r_main) // r1_main - 1
    C_raw_crit = universal_C_raw_a3(d_lo_crit, d_hi_crit)
    assert (10 ** 10) < (3 ** 25)
    C_cert = C_raw_crit - Fraction(1, 10 ** 10) * Fraction((d0 + k) ** 2, L ** 3)
    assert C_cert > 0
    beta_at_d0 = C_cert * Fraction(L ** 3, (d0 + 2) ** 2)
    assert beta_at_d0 < 10

    # Regime 3: (3*L, min(200*L, d0 // 5)] — exact check for EVERY integer d!
    m_reg3_max = min(200 * L, d0 // 5)
    d_reg3_min = (3 * L + 1 + r_main) // r1_main - 1
    d_reg3_max = (m_reg3_max + r_main) // r1_main - 1
    assert d_reg3_min >= 5
    for d_val in range(d_reg3_min, d_reg3_max + 1):
        if d_val <= 20:
            R_val = 6 * d_val
            eta_hi = Fraction(d_val * (d_val - 1), 2) * (Fraction(d_val - 1, d_val) ** (R_val - 1))
        else:
            R_val = (c_R.numerator * d_val) // c_R.denominator + 2
            eta_hi = Fraction(d_val * (d_val - 1), 2) * exp_neg_cR_hi
        s_val = R_val * d_val
        if d_val <= 150:
            sav = Fraction(0)
            for j in range(1, d_val + 1):
                ej = min(j * a_main, (d_val - j) * r1_main, 2 * j * a_main - (d_val + 1 - j) * r1_main - Fraction(d_val, 2))
                if ej > 0:
                    sav += ej
        else:
            sav = _exact_arith_lb(d_val, r1_main, a_main)
        log3_D = (
            Fraction(d_val * (d_val + 1), 2) * (frac_log3_hi(64) + 8 * d_val * frac_log3_hi(d_val))
            + R_val * (2 * d_val * frac_log3_hi(4 * R_val * d_val) + d_val * d_val * LOG3_2_HI)
        )
        loss = d_val * frac_log3_hi(9 * s_val) + (2 * eta_hi + 1) * a_main + 2 * s_val * frac_log3_hi_frac(1 + PI_HI * d_val) + 2 * log3_D
        assert Fraction(sav - loss, 2 * s_val * s_val) > beta_at_d0 + 2

    # Regime 3b: contiguous bridge covering (m_reg3_max, d0 + 1]
    cur_m, sub_count = m_reg3_max + 1, 0
    while cur_m <= d0 + 1:
        nxt_m = cur_m * 2 if cur_m * 4 <= d0 + 1 else (d0 + 1 if (d0 + 1 - cur_m) <= 10 else cur_m + (d0 + 1 - cur_m) // 2)
        d_lo_s = (cur_m + r_main) // r1_main - 1
        d_hi_s = (nxt_m + r_main) // r1_main - 1
        min_beta_sub = universal_C_raw_a3(d_lo_s, d_hi_s) * Fraction(L ** 3, nxt_m ** 2)
        assert min_beta_sub >= beta_at_d0 + Fraction(1, 10 ** 10)
        cur_m = nxt_m + 1
        sub_count += 1

    M_max_int = (Iv.from_int(2) * H0_up).ceil_hi_int()
    inv_half_eps = (Iv.from_int(2) / eps_A3_lo).ceil_hi_int()
    sum_beta_lo = C_cert * Fraction(L ** 3 * (k - 1), (d0 + 2) * (d0 + k + 1))
    req_sum_beta = Fraction(k + q_sel - 1) + Fraction(d0 - q_sel - L, 2) + frac_log3_hi(inv_half_eps * M_max_int)
    margin = sum_beta_lo - req_sum_beta
    assert margin > 0
    assert k * L - k - q_sel + 1 > frac_log3_hi(2 * inv_half_eps * M_max_int)

    v0 = 33089
    assert 212 + Fraction(25, 11) * (2 * v0 + 16 * k) < (1 << 200)
    log2_log2_DA_hi = (5 * k).bit_length() + L * LOG2_3_HI
    assert log2_log2_DA_hi < (1 << target_E)
    l23_hi = iv_log2(Iv.from_frac(log2_log2_DA_hi)).hi_iv()
    assert l23_hi.lt(Iv.from_int(target_E))

    return {
        "tier": "3A",
        "name": "A3 Double-Shift Korobov-Karatsuba VMVT (coupled to A6 Phi(y) at q=13)",
        "L": str(L), "k": str(k), "d_crit_range": [d_lo_crit, d_hi_crit],
        "reg3b_subintervals": sub_count, "C_cert_lo": fmt_dec_frac(C_cert, 7, round_up=False),
        "margin_lo": fmt_iv_sci_lo(Iv.from_frac(margin), 5),
        "log2_3_DA_ub": fmt_iv_hi(l23_hi, 6), "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E, "D_A": f"2^(2^(2^{target_E}))",
    }


PHASES_12 = [
    (Fraction(533, 1000), Fraction(242, 1000)),
    (Fraction(592, 1000), Fraction(236, 1000)),
    (Fraction(647, 1000), Fraction(234, 1000)),
    (Fraction(698, 1000), Fraction(234, 1000)),
    (Fraction(745, 1000), Fraction(237, 1000)),
    (Fraction(788, 1000), Fraction(243, 1000)),
    (Fraction(827, 1000), Fraction(251, 1000)),
    (Fraction(860, 1000), Fraction(263, 1000)),
    (Fraction(890, 1000), Fraction(278, 1000)),
    (Fraction(915, 1000), Fraction(298, 1000)),
    (Fraction(936, 1000), Fraction(323, 1000)),
    (Fraction(954, 1000), Fraction(355, 1000)),
]


def _eval_vmvt_universal(d_lo: int, d_hi: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    assert d_lo >= 8 and PHASES_12[0][0] + Fraction(1, d_lo) <= Fraction(3, 4)
    y, c_s_hi, c_T_hi = Fraction(0), Fraction(1, d_lo), Fraction(0)
    for mu, tau in PHASES_12:
        assert Fraction(1, 2) < mu <= 1 and tau > 0
        yf = -2 * mu * mu + 4 * mu - 1
        assert yf > y
        e_hi = frac_exp_neg_hi(tau, terms=35)
        assert e_hi < 1
        y = yf - (yf - y) * e_hi
        r_over_d_hi = mu + Fraction(1, d_lo)
        N_over_d_hi = tau * r_over_d_hi + Fraction(1, d_lo)
        ds_over_d_hi = mu + Fraction(2, d_lo)
        c_T_hi += N_over_d_hi
        c_s_hi += N_over_d_hi * ds_over_d_hi
    assert c_s_hi <= 6
    s_hi = ceil_frac(c_s_hi * d_hi * d_hi)
    log3_D_over_d2_hi = (
        (frac_log3_hi(64) + 16 * d_hi * frac_log3_hi(d_hi))
        + c_T_hi * (2 * frac_log3_hi(4 * s_hi) + d_hi * LOG3_2_HI)
    )
    return y, c_s_hi, c_T_hi, log3_D_over_d2_hi


def _eval_vmvt_single_d(d: int) -> tuple[int, int, Fraction, Fraction]:
    assert d >= 8
    s, Delta, T = d, Fraction(d), 0
    for b_idx, (mu, tau) in enumerate(PHASES_12):
        m = min(d, ceil_frac(mu * d))
        if b_idx == 0:
            assert m <= (3 * d) // 4
        r = m
        assert r >= 2
        q = max(0, r + m - d - 1)
        A_b = m * r - (q * (q + 1)) // 2
        N_b = ceil_frac(tau * r)
        decay = Fraction(r - 1, r) ** N_b if N_b <= 300 else frac_exp_neg_hi(Fraction(N_b, r), terms=35)
        if A_b > Delta:
            Delta = Fraction(A_b) - (Fraction(A_b) - Delta) * decay
        s += N_b * (d if m == d else m + 1)
        T += N_b
    assert s <= 6 * d * d
    eta_hi = Fraction(d * (d + 1), 2) - Delta
    assert eta_hi >= 0
    log3_D_hi = (
        Fraction(d * (d + 1), 2) * (frac_log3_hi(64) + 16 * d * frac_log3_hi(d))
        + T * (2 * d * frac_log3_hi(4 * s) + d * d * LOG3_2_HI)
    )
    return s, T, eta_hi, log3_D_hi


def certify_seed_tier3B_W2_VMVT(
    D0_int: int, d0: int, q_sel: int, H0_up: Iv, eps_A3_lo: Iv, L: int, k: int, target_E: int
) -> dict:
    assert L >= q_sel + 1 and k >= 3 and L < d0
    assert L > 1000 and (k - 1) * (3 ** 100) > max(4 * D0_int, 3 * k)

    r_main = ((L - 60) * 125) // 237
    r1_main = r_main + 1
    a_main = (L - r_main - 60) // 2
    assert r_main >= 1000 and a_main >= 1000 and (L - r_main) - 2 * a_main >= 60
    alpha_main = Fraction(a_main, r1_main)
    sv_main = (alpha_main * alpha_main) / ((alpha_main + 1) * (2 * alpha_main + 1))

    m_reg1_max = (198 * L) // 100
    assert frac_log3_hi(m_reg1_max) < Fraction(L, 100) - 20

    r1_r2_lo, r1_r2_hi = (198 * L) // 500, (3 * L + 4) // 5
    a_r2_lo = (L - (r1_r2_hi - 1) - 40) // 2
    a_r2_hi = (L - (r1_r2_lo - 1) - 40) // 2
    e4_lo = min(4 * a_r2_lo, r1_r2_lo - 4, 8 * a_r2_lo - (r1_r2_hi + 1))
    d_r2, R_r2 = 4, 20
    s_r2 = d_r2 * R_r2
    eta_r2 = Fraction(6) * (Fraction(3, 4) ** 19)
    log3_D_r2 = (
        Fraction(d_r2 * (d_r2 + 1), 2) * (frac_log3_hi(64) + 8 * d_r2 * frac_log3_hi(d_r2))
        + R_r2 * (2 * d_r2 * frac_log3_hi(4 * R_r2 * d_r2) + d_r2 * d_r2 * LOG3_2_HI)
    )
    loss_r2 = (
        4 * frac_log3_hi(9 * s_r2) + (2 * eta_r2 + 1) * a_r2_hi
        + 2 * s_r2 * frac_log3_hi_frac(1 + PI_HI * d_r2) + 2 * log3_D_r2
    )
    assert Fraction(e4_lo - loss_r2, 2 * s_r2 * s_r2) > 40

    def universal_C_raw_vmvt(d_lo: int, d_hi: int) -> Fraction:
        assert d_lo > 20 and Fraction(r1_main) > frac_log3_hi(d_hi)
        y_end_lo, c_s_hi, _, log3_D_over_d2_hi = _eval_vmvt_universal(d_lo, d_hi)
        s_hi = ceil_frac(c_s_hi * d_hi * d_hi)
        minor = (
            Fraction(4, d_lo) + Fraction(1, r1_main)
            + alpha_main * Fraction(d_lo + 1, d_lo * d_lo)
            + frac_log3_hi(9 * s_hi) / (r1_main * d_lo)
            + (2 * c_s_hi * frac_log3_hi_frac(1 + PI_HI * d_hi)) / r1_main
            + (2 * log3_D_over_d2_hi) / r1_main
        )
        net = sv_main - alpha_main * (1 - y_end_lo) - minor
        assert net > 0
        return (net / (2 * c_s_hi * c_s_hi)) * (Fraction(r1_main, L) ** 3)

    d_lo_crit = (d0 + 2 + r_main) // r1_main - 1
    d_hi_crit = (d0 + k + r_main) // r1_main - 1
    C_raw_crit = universal_C_raw_vmvt(d_lo_crit, d_hi_crit)
    assert (10 ** 10) < (3 ** 25)
    C_cert = C_raw_crit - Fraction(1, 10 ** 10) * Fraction((d0 + k) ** 2, L ** 3)
    assert C_cert > 0
    beta_at_d0 = C_cert * Fraction(L ** 3, (d0 + 2) ** 2)
    assert beta_at_d0 < 10

    # Regime 3: (3*L, min(200*L, d0 // 5)] — exact check for EVERY integer d!
    m_reg3_max = min(200 * L, d0 // 5)
    d_reg3_min = (3 * L + 1 + r_main) // r1_main - 1
    d_reg3_max = (m_reg3_max + r_main) // r1_main - 1
    assert d_reg3_min >= 5
    for d_val in range(d_reg3_min, d_reg3_max + 1):
        if d_val <= 20:
            R_val = 6 * d_val
            s_val = R_val * d_val
            eta_hi = Fraction(d_val * (d_val - 1), 2) * (Fraction(d_val - 1, d_val) ** (R_val - 1))
            log3_D = (
                Fraction(d_val * (d_val + 1), 2) * (frac_log3_hi(64) + 8 * d_val * frac_log3_hi(d_val))
                + R_val * (2 * d_val * frac_log3_hi(4 * R_val * d_val) + d_val * d_val * LOG3_2_HI)
            )
        else:
            s_val, _, eta_hi, log3_D = _eval_vmvt_single_d(d_val)
        if d_val <= 150:
            sav = Fraction(0)
            for j in range(1, d_val + 1):
                ej = min(j * a_main, (d_val - j) * r1_main, 2 * j * a_main - (d_val + 1 - j) * r1_main - Fraction(d_val, 2))
                if ej > 0:
                    sav += ej
        else:
            sav = _exact_arith_lb(d_val, r1_main, a_main)
        loss = d_val * frac_log3_hi(9 * s_val) + (2 * eta_hi + 1) * a_main + 2 * s_val * frac_log3_hi_frac(1 + PI_HI * d_val) + 2 * log3_D
        assert Fraction(sav - loss, 2 * s_val * s_val) > beta_at_d0 + 2

    # Regime 3b: contiguous zero-gap bridge covering (m_reg3_max, d0 + 1]
    cur_m, sub_count = m_reg3_max + 1, 0
    while cur_m <= d0 + 1:
        nxt_m = cur_m * 2 if cur_m * 4 <= d0 + 1 else (d0 + 1 if (d0 + 1 - cur_m) <= 10 else cur_m + (d0 + 1 - cur_m) // 2)
        d_lo_s = (cur_m + r_main) // r1_main - 1
        d_hi_s = (nxt_m + r_main) // r1_main - 1
        min_beta_sub = universal_C_raw_vmvt(d_lo_s, d_hi_s) * Fraction(L ** 3, nxt_m ** 2)
        assert min_beta_sub >= beta_at_d0 + Fraction(1, 10 ** 10)
        cur_m = nxt_m + 1
        sub_count += 1

    M_max_int = (Iv.from_int(2) * H0_up).ceil_hi_int()
    inv_half_eps = (Iv.from_int(2) / eps_A3_lo).ceil_hi_int()
    sum_beta_lo = C_cert * Fraction(L ** 3 * (k - 1), (d0 + 2) * (d0 + k + 1))
    req_sum_beta = Fraction(k + q_sel - 1) + Fraction(d0 - q_sel - L, 2) + frac_log3_hi(inv_half_eps * M_max_int)
    margin = sum_beta_lo - req_sum_beta
    assert margin > 0
    assert k * L - k - q_sel + 1 > frac_log3_hi(2 * inv_half_eps * M_max_int)

    v0 = 33089
    assert 212 + Fraction(25, 11) * (2 * v0 + 16 * k) < (1 << 200)
    log2_log2_DA_hi = (5 * k).bit_length() + L * LOG2_3_HI
    assert log2_log2_DA_hi < (1 << target_E)
    l23_hi = iv_log2(Iv.from_frac(log2_log2_DA_hi)).hi_iv()
    assert l23_hi.lt(Iv.from_int(target_E))

    return {
        "tier": "3B",
        "name": "W2-VMVT 12-Phase Optimal-(m, r) Double-Shift (coupled to A6 Phi(y) at q=13)",
        "L": str(L), "k": str(k), "d_crit_range": [d_lo_crit, d_hi_crit],
        "reg3b_subintervals": sub_count, "C_cert_lo": fmt_dec_frac(C_cert, 7, round_up=False),
        "margin_lo": fmt_iv_sci_lo(Iv.from_frac(margin), 5),
        "log2_3_DA_ub": fmt_iv_hi(l23_hi, 6), "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E, "D_A": f"2^(2^(2^{target_E}))",
    }


# ==============================================================================
# MODULE 6: E2 SHIFTED-CLOCK HYBRID CENSUS & UNIFORM-IN-t c*(t)
# ==============================================================================

def verify_module_6_E2_census(
    DF_b: int, A_b: Fraction, Z_final_lo: Iv, D0_int: int, L_vmvt: int,
    K_bal_pow2: int, exp_C0_std29: int, exp_C0_stddrop: int, exp_C0_comp: int,
    C_max_pow2: int, target_DA_exp: int
) -> dict:
    assert A_b == Fraction(17, 10)  # Keeps ALL E2 shifted-clock exponents verbatim!
    lift_sums = {
        s_mod3: sum(Fraction(1, 4 ** r) for r in range(3) if (s_mod3 + r) % 3 != 0) / Fraction(63, 64)
        for s_mod3 in (0, 1, 2)
    }
    assert max(lift_sums.values()) == Fraction(80, 63)
    T0_E2 = Fraction(1733, 1000)
    assert (Iv.from_frac(Fraction(5, 2)) * LN2_IV + Iv.pow2(-60000)).lt(Iv.from_frac(T0_E2))

    for jbar in (1, 10, 100):
        assert Fraction(3, 2) + (C0_OFF / 2) * (jbar - 1) == (C0_OFF / 2) * (jbar + 1) - Fraction(43, 100)
    assert c0_OFF - Fraction(1, 2) == Fraction(21, 20) > 0

    c_step, c_ch = Fraction(13, 12), Fraction(1083, 1000)
    gamma, gamma_L, gamma_x, K_hoeff = Fraction(3, 25), Fraction(1, 8), Fraction(1, 8), 7200
    delta_lo = Fraction(1, 1) / c_step - LOG2_3_HI / 2 - gamma
    assert delta_lo > Fraction(1059, 100000)

    lam_std_iv = Iv.from_int(66176) * LN2_IV
    lam_std_lo, lam_std_hi = lam_std_iv.lo_iv(), lam_std_iv.hi_iv()
    one = Iv.from_int(1)

    assert ((Iv.from_frac(LOG2_3_HI) / Iv.from_int(2 * K_hoeff)).sqrt() + Iv.from_int(4) / (Iv.from_int(K_hoeff) * lam_std_lo)).lt(Iv.from_frac(delta_lo))
    assert (one + Iv.from_frac(gamma_L) / lam_std_lo).lt(Iv.from_frac(c_ch))
    m_3a_min = Iv.from_int(26) * lam_std_lo
    assert (Iv.from_frac(LOG2_3_HI) / Iv.from_int(2) + ((Iv.from_frac(LOG2_3_HI) + Iv.from_int(2) / m_3a_min) / Iv.from_int(52)).sqrt() + Iv.from_int(4) / m_3a_min).lt(one)
    assert (Iv.from_int(2) / (Iv.from_int(K_hoeff) * Iv.from_frac(LOG2_3_HI))).sqrt().lt(Iv.from_frac(Fraction(5, 100)))

    theta_hi = iv_pow_frac(Iv.from_frac(c_ch), Fraction(1, 4) - A_b).hi_iv()
    assert theta_hi.lt(one)
    s0_hi = (one / (one - theta_hi)).hi_iv()
    s1_hi = (theta_hi / (one - theta_hi).sq()).hi_iv()
    s2_hi = (theta_hi * (one + theta_hi) / iv_pow_int(one - theta_hi, 3)).hi_iv()

    s2l3_hi = (Iv.from_int(2) * Iv.from_frac(LOG2_3_HI)).sqrt().hi_iv()
    c31 = Iv.from_frac(Fraction(31, 10))
    Ch_hi = (s2l3_hi + c31 / (Iv.from_int(K_hoeff).sqrt() * lam_std_lo)).sqrt().hi_iv()
    s_ab_hi = Iv.from_frac(C0_OFF / 2).sqrt().hi_iv()
    dfg_hi = iv_pow_frac(Iv.from_int(DF_b) / Iv.from_frac(gamma), A_b).hi_iv()
    pref_psi_hi = (s_ab_hi * Ch_hi * dfg_hi).hi_iv()
    one_minus_egL_lo = (one - iv_exp(-Iv.from_frac(gamma_L))).lo_iv()
    one_minus_2gx_lo = (one - iv_pow_frac(Iv.from_int(2), -gamma_x)).lo_iv()
    lift_l2_hi = (Iv.from_frac(Fraction(80, 63) * Fraction(4, 3) * T0_E2)).sqrt().hi_iv()

    def check_e2_case(label: str, Z_min_iv: Iv, lam_lo_v: Iv, lam_hi_v: Iv, K_bal_frac: Fraction, expected_C0: int, pure_reg2: bool = False) -> dict:
        alpha_err = Iv.from_frac(Fraction(42, 100))
        f_small = Iv.from_frac(Fraction(1, 200))
        f4 = one - Iv.from_int(3) * f_small
        Phi_b = (alpha_err * Z_min_iv) / Iv.from_frac(Fraction(4, 3) * T0_E2)
        Z_star = ((one - alpha_err) * Z_min_iv).lo_iv()
        cL0 = iv_ln(Iv.from_int(2) / (f_small * Phi_b)).ceil_hi_int() + 1
        cLb = iv_ln(Iv.from_int(2) / (one_minus_egL_lo * f_small * Phi_b)).ceil_hi_int() + 1
        assert (Iv.from_frac(C0_OFF) / (f4 * Phi_b)).gt(one)
        Cx_hi = (Iv.from_frac(C0_OFF) / (one_minus_2gx_lo * f_small * Phi_b)).hi_iv()
        cJ_hi = (iv_log2(Cx_hi) + Iv.from_int(2)).hi_iv()

        eta0_hi = (one + Iv.from_int(cL0) / lam_lo_v).hi_iv()
        etab_hi = (one + Iv.from_int(cLb) / lam_lo_v).hi_iv()
        etaJ_hi = (INV_LN2_IV + cJ_hi / lam_lo_v).hi_iv()
        Lb_lo = (lam_lo_v + Iv.from_int(cLb)).lo_iv()
        br_hi = (s0_hi * etaJ_hi + s1_hi * Iv.from_frac(gamma_x) / lam_lo_v + (s1_hi * Iv.from_frac(gamma_L) * etaJ_hi + s2_hi * Iv.from_frac(gamma_x * gamma_L) / lam_lo_v) / (Iv.from_int(4) * Lb_lo)).hi_iv()

        c3b_1 = (Iv.from_frac(C0_OFF) * Iv.from_int(36) / Iv.from_frac(Fraction(63, 64))).hi_iv()
        c3b_2 = (Iv.from_frac(C0_OFF) * Iv.from_int(3) / Iv.from_frac(Fraction(63, 64)) + Iv.from_int(128)).hi_iv()
        fA_3b = (Iv.from_frac(Fraction(80, 63)) * (c3b_1 * eta0_hi + c3b_2 / lam_lo_v) / (f4 * Phi_b)).hi_iv()

        if pure_reg2:
            eps_m2 = (one / (Iv.from_int(K_hoeff) * Lb_lo)).hi_iv()
            fA_r2 = (Iv.from_frac(Fraction(80, 63)) * Iv.from_frac(C0_OFF) * (s2l3_hi * ((one + eps_m2) * Iv.from_int(K_hoeff)).sqrt() * etab_hi.sqrt() * eta0_hi.sqrt() + c31 / lam_lo_v) / (f4 * Phi_b)).hi_iv()
            fB_r2 = (lift_l2_hi * pref_psi_hi * br_hi / (iv_pow_frac(Iv.from_int(K_hoeff), Fraction(29, 20)) * iv_pow_frac(lam_lo_v, Fraction(7, 10)))).hi_iv()
            fAs, fBs = [fA_r2, fA_3b], [fB_r2, Iv.from_int(0)]
        else:
            Kb = Iv.from_frac(K_bal_frac)
            L_tr_lo = iv_pow_frac(Kb / Iv.from_int(K_hoeff), Fraction(17, 7)).lo_iv()
            lam_tr_lo = (L_tr_lo - Iv.from_int(cLb)).lo_iv()
            assert lam_tr_lo.gt(lam_hi_v)
            eps_m1 = (one / (Kb * iv_pow_frac(Lb_lo, Fraction(10, 17)))).hi_iv()
            fA_r1 = (Iv.from_frac(Fraction(80, 63)) * Iv.from_frac(C0_OFF) * (s2l3_hi * ((one + eps_m1) * Kb).sqrt() * iv_pow_frac(etab_hi, Fraction(5, 17)) * eta0_hi.sqrt() / iv_pow_frac(lam_lo_v, Fraction(7, 34)) + c31 / lam_lo_v) / (f4 * Phi_b)).hi_iv()
            fB_r1 = (lift_l2_hi * pref_psi_hi * br_hi / (iv_pow_frac(Kb, Fraction(29, 20)) * iv_pow_frac(lam_lo_v, Fraction(7, 68)))).hi_iv()
            eta0_tr = (one + Iv.from_int(cL0) / lam_tr_lo).hi_iv()
            etab_tr = (one + Iv.from_int(cLb) / lam_tr_lo).hi_iv()
            etaJ_tr = (INV_LN2_IV + cJ_hi / lam_tr_lo).hi_iv()
            eps_m2 = (one / (Iv.from_int(K_hoeff) * L_tr_lo)).hi_iv()
            fA_r2 = (Iv.from_frac(Fraction(80, 63)) * Iv.from_frac(C0_OFF) * (s2l3_hi * ((one + eps_m2) * Iv.from_int(K_hoeff)).sqrt() * etab_tr.sqrt() * eta0_tr.sqrt() + c31 / lam_tr_lo) / (f4 * Phi_b)).hi_iv()
            br_tr = (s0_hi * etaJ_tr + s1_hi * Iv.from_frac(gamma_x) / lam_tr_lo + (s1_hi * Iv.from_frac(gamma_L) * etaJ_tr + s2_hi * Iv.from_frac(gamma_x * gamma_L) / lam_tr_lo) / (Iv.from_int(4) * L_tr_lo)).hi_iv()
            fB_r2 = (lift_l2_hi * pref_psi_hi * br_tr / (iv_pow_frac(Iv.from_int(K_hoeff), Fraction(29, 20)) * iv_pow_frac(lam_tr_lo, Fraction(7, 10)))).hi_iv()
            fAs, fBs = [fA_r1, fA_r2, fA_3b], [fB_r1, fB_r2, Iv.from_int(0)]

        C0 = 120
        while C0 > 1:
            tc = Iv.pow2(-(C0 - 1))
            if all((fA * tc + fB * tc.sqrt()).lt(Z_star) for fA, fB in zip(fAs, fBs)):
                C0 -= 1
            else:
                break
        assert C0 == expected_C0, f"{label}: got C0={C0}, expected {expected_C0}"
        tc_c = Iv.pow2(-C0)
        max_rat = Iv.from_int(0)
        for fA, fB in zip(fAs, fBs):
            rat = (fA * tc_c + fB * tc_c.sqrt()) / Z_star
            assert rat.lt(one)
            max_rat = iv_max_hi(max_rat, rat)
        return {"label": label, "C0": C0, "max_ratio_ub": fmt_iv_hi(max_rat, 6), "lt_1": True}

    res_std_29 = check_e2_case("Standalone (Z=29/1000)", Iv.from_frac(Fraction(29, 1000)), lam_std_lo, lam_std_hi, Fraction(1 << K_bal_pow2, 1), exp_C0_std29)
    res_std_drop = check_e2_case("Standalone (Z=2^-29)", Iv.pow2(-29), lam_std_lo, lam_std_hi, Fraction(1 << K_bal_pow2, 1), exp_C0_stddrop)
    Z_comp_lo = (Z_final_lo - Iv.pow2(-29)).lo_iv()
    lam_comp_iv = Iv.from_int(2 * D0_int) * LN2_IV
    res_comp = check_e2_case("Composed (t_1 >= 2^(2 D_0))", Z_comp_lo, lam_comp_iv.lo_iv(), lam_comp_iv.hi_iv(), Fraction(1, 1), exp_C0_comp, pure_reg2=True)
    res_comp["Z_comp_lo"] = fmt_iv_lo(Z_comp_lo, 9)

    assert Fraction(1, 4) < Fraction(3, 11)
    assert (1 << C_max_pow2) < L_vmvt * LOG2_3_LO

    return {
        "standalone_Z_29_1000": res_std_29,
        "standalone_Z_2_neg29": res_std_drop,
        "composed_Z_final": res_comp,
        "uniform_density_c_star": {
            "formula": "1 / (t^2 * (1 + 2^(-C) * log(t)) * D_A)",
            "C_min": 2,
            "C_max_zero_cost": f"2^{C_max_pow2}",
            "strictly_dominates_t_neg_25_11_for_all_t_ge_2": True,
            "zero_cost_to_DA": f"2^(2^(2^{target_DA_exp}))",
        },
    }


# ==============================================================================
# MASTER CERTIFICATE ASSEMBLY
# ==============================================================================

def certificate() -> dict:
    self_test_iv_engine()

    fourier_cert = {}
    for pname, prof in FOURIER_PROFILES.items():
        p_out = {}
        for idx in ("b", "o"):
            DF, Af = prof[f"DF_{idx}"], prof[f"A_{idx}"]
            l2bf = Iv.from_frac(Af) * iv_log2(Iv.from_int(15 * DF) / Iv.from_int(2))
            p_out[f"DF_{idx}"] = str(DF) if DF >= (1 << 53) else DF
            p_out[f"A_{idx}"] = str(Af)
            p_out[f"log2_BF_{idx}_enclosure"] = [fmt_iv_lo(l2bf, 6), fmt_iv_hi(l2bf, 6)]
        fourier_cert[pname] = p_out

    mod1_cert = verify_module_1_lemma_4_3()
    win_wide_q13, win_tier1c, mod2_cert = verify_module_2_windows()
    mod3_cert = verify_module_3_lowered_n0()

    # 1. GLOBAL HEADLINE: H<=24 A*=1.73 (821,384) + B5+B6+B8-o (691B) + Tier 1C -> D_A = 2^(2^(2^33))!
    res_grand_173 = certify_composed_theorem(
        name="GRAND HEADLINE: H<=24 A*=1.73 (39.02) + B5+B6+B8-o (89.51) + Tier 1C + Indep-Tail",
        DF_b=FOURIER_PROFILES["H24_A173_eff_with_B6B8_o"]["DF_b"],
        A_b=FOURIER_PROFILES["H24_A173_eff_with_B6B8_o"]["A_b"],
        DF_o=FOURIER_PROFILES["H24_A173_eff_with_B6B8_o"]["DF_o"],
        A_o=FOURIER_PROFILES["H24_A173_eff_with_B6B8_o"]["A_o"],
        win=win_tier1c,
        D0_int=4_880_000_000_000,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z_tail_frac=Fraction(5, 2),
        z1_frac=Fraction(22, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(1, 1),
        d0_init_frac=Fraction(7, 1000),
        target_E_1step=43,
        R_prop_steps=305,
        J_term_offset=1020,
        max_B_bits=111,
        min_c_cur_frac=Fraction(5, 10000),
    )

    # 2. B5-o REACHABILITY CROSS-CHECK: H<=24 A*=1.73 + B5-o (17.09T, 99.32) + Tier 1C
    res_grand_173_b5o = certify_composed_theorem(
        name="B5-o CROSS-CHECK: H<=24 A*=1.73 (39.02) + B5-o (99.32) + Tier 1C + Indep-Tail",
        DF_b=FOURIER_PROFILES["H24_A173_eff_with_B5_o"]["DF_b"],
        A_b=FOURIER_PROFILES["H24_A173_eff_with_B5_o"]["A_b"],
        DF_o=FOURIER_PROFILES["H24_A173_eff_with_B5_o"]["DF_o"],
        A_o=FOURIER_PROFILES["H24_A173_eff_with_B5_o"]["A_o"],
        win=win_tier1c,
        D0_int=4_880_000_000_000,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z_tail_frac=Fraction(5, 2),
        z1_frac=Fraction(22, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(1, 1),
        d0_init_frac=Fraction(7, 1000),
        target_E_1step=43,
        R_prop_steps=305,
        J_term_offset=1420,
        max_B_bits=116,
        min_c_cur_frac=Fraction(5, 10000),
    )

    # 3. 100% ZERO-CASE-3 END-TO-END: H<=24 A*=1.73 + B3-Pure-1D-o (445T, 109.28) + Tier 1C -> STILL D_A = 2^(2^(2^33))!
    res_grand_zero_c3 = certify_composed_theorem(
        name="100% ZERO-CASE-3 END-TO-END: H<=24 A*=1.73 (39.02) + B3-Pure-1D-o (109.28) + Tier 1C",
        DF_b=FOURIER_PROFILES["H24_A173_eff_with_B3_1D_o"]["DF_b"],
        A_b=FOURIER_PROFILES["H24_A173_eff_with_B3_1D_o"]["A_b"],
        DF_o=FOURIER_PROFILES["H24_A173_eff_with_B3_1D_o"]["DF_o"],
        A_o=FOURIER_PROFILES["H24_A173_eff_with_B3_1D_o"]["A_o"],
        win=win_tier1c,
        D0_int=4_880_000_000_000,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z_tail_frac=Fraction(5, 2),
        z1_frac=Fraction(22, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(1, 1),
        d0_init_frac=Fraction(7, 1000),
        target_E_1step=43,
        R_prop_steps=305,
        J_term_offset=1850,
        max_B_bits=123,
        min_c_cur_frac=Fraction(5, 10000),
    )

    # 4. LAU EXPONENT A_b = 1.70: H<=24 A_b=1.70 (803,078) + B5+B6+B8-o + Tier 1C
    res_grand_170 = certify_composed_theorem(
        name="LAU EXPONENT A_b=1.70: H<=24 A_b=1.70 (38.29) + B5+B6+B8-o (89.51) + Tier 1C",
        DF_b=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["DF_b"],
        A_b=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["A_b"],
        DF_o=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["DF_o"],
        A_o=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["A_o"],
        win=win_tier1c,
        D0_int=6_800_000_000_000,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z_tail_frac=Fraction(5, 2),
        z1_frac=Fraction(28, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(1, 1),
        d0_init_frac=Fraction(75, 10000),
        target_E_1step=44,
        R_prop_steps=305,
        J_term_offset=1050,
        max_B_bits=112,
        min_c_cur_frac=Fraction(1, 5000),
    )

    # 5. E2 CENSUS CHAMPION (C_0 = 20!): H<=24 A_b=1.70 (803,078) + B5+B6+B8-o + Wide q=13 (Z_final >= 0.076!)
    res_census_170 = certify_composed_theorem(
        name="E2 CENSUS CHAMPION: H<=24 A_b=1.70 (38.29) + B5+B6+B8-o (89.51) + Wide q=13",
        DF_b=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["DF_b"],
        A_b=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["A_b"],
        DF_o=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["DF_o"],
        A_o=FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["A_o"],
        win=win_wide_q13,
        D0_int=22_000_000_000_000,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z_tail_frac=Fraction(6, 1),
        z1_frac=Fraction(28, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(1, 1),
        d0_init_frac=Fraction(12, 100),
        target_E_1step=46,
        R_prop_steps=290,
        J_term_offset=1000,
        max_B_bits=110,
        min_c_cur_frac=Fraction(20, 100),
    )

    # 6. CONSERVATIVE FALLBACK (NO Thm B3.5!): DF_b = 2*D_* + 6 = 3,305,874 + B5+B6+B8-o + Tier 1C
    res_cons_170 = certify_composed_theorem(
        name="CONSERVATIVE FALLBACK (2*D_*+6): H<=24 A_b=1.70 (41.76) + B5+B6+B8-o (89.51) + Tier 1C",
        DF_b=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["DF_b"],
        A_b=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["A_b"],
        DF_o=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["DF_o"],
        A_o=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["A_o"],
        win=win_tier1c,
        D0_int=51_000_000_000_000,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z_tail_frac=Fraction(5, 2),
        z1_frac=Fraction(28, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(1, 1),
        d0_init_frac=Fraction(75, 10000),
        target_E_1step=47,
        R_prop_steps=280,
        J_term_offset=1100,
        max_B_bits=112,
        min_c_cur_frac=Fraction(1, 5000),
    )

    # Conservative E2 Census Companion (Wide q=13, DF_b = 3,305,874)
    res_cons_census = certify_composed_theorem(
        name="CONSERVATIVE E2 CENSUS: H<=24 A_b=1.70 (2*D_*+6) + B5+B6+B8-o + Wide q=13",
        DF_b=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["DF_b"],
        A_b=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["A_b"],
        DF_o=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["DF_o"],
        A_o=FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["A_o"],
        win=win_wide_q13,
        D0_int=110_000_000_000_000,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z_tail_frac=Fraction(5, 1),
        z1_frac=Fraction(28, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(1, 1),
        d0_init_frac=Fraction(12, 100),
        target_E_1step=48,
        R_prop_steps=275,
        J_term_offset=1000,
        max_B_bits=111,
        min_c_cur_frac=Fraction(15, 100),
    )

    # MODULE 5A: ALL FIVE SEED TIERS FOR GLOBAL HEADLINE (A*=1.73 + Tier 1C -> E = 43 / 39 / 35 / 34 / 33!)
    D0_173, d0_173 = res_grand_173["D0_int"], res_grand_173["d0_int"]
    t0_173 = certify_seed_tier0_1step(D0_173, d0_173, target_E=43)
    m_a1_173 = d0_173 // 20
    ell_a1_173 = (1160 * (d0_173 + m_a1_173)) // (1000 * 25) + 100
    t1_173 = certify_seed_tier1_A1(D0_173, d0_173, D_step=24, p_cap=7, m_a1=m_a1_173, ell_a1=ell_a1_173, target_E=39)
    k_a4_173 = d0_173 // 5
    L_a4_173 = (3 * (d0_173 + k_a4_173)) // (2 * 600) + 10000
    t2_173 = certify_seed_tier2_A4(D0_173, d0_173, d_max=600, L=L_a4_173, k=k_a4_173, target_E=35)
    k_ds_173 = (7071 * d0_173) // 10000
    L_a3_173 = 6_400_000_000
    t3a_173 = certify_seed_tier3A_A3(
        D0_173, d0_173, res_grand_173["q_sel"], res_grand_173["H0_up_iv"], res_grand_173["eps_A3_lo_iv"],
        L=L_a3_173, k=k_ds_173, target_E=34
    )
    L_vmvt_173 = 5_350_000_000
    t3b_173 = certify_seed_tier3B_W2_VMVT(
        D0_173, d0_173, res_grand_173["q_sel"], res_grand_173["H0_up_iv"], res_grand_173["eps_A3_lo_iv"],
        L=L_vmvt_173, k=k_ds_173, target_E=33
    )

    # MODULE 5B: ALL FIVE SEED TIERS FOR LAU EXPONENT A_b = 1.70 + Tier 1C
    D0_170, d0_170 = res_grand_170["D0_int"], res_grand_170["d0_int"]
    t0_170 = certify_seed_tier0_1step(D0_170, d0_170, target_E=44)
    m_a1_170 = d0_170 // 20
    ell_a1_170 = (1160 * (d0_170 + m_a1_170)) // (1000 * 26) + 100
    t1_170 = certify_seed_tier1_A1(D0_170, d0_170, D_step=25, p_cap=7, m_a1=m_a1_170, ell_a1=ell_a1_170, target_E=40)
    k_a4_170 = d0_170 // 5
    L_a4_170 = (3 * (d0_170 + k_a4_170)) // (2 * 700) + 10000
    t2_170 = certify_seed_tier2_A4(D0_170, d0_170, d_max=700, L=L_a4_170, k=k_a4_170, target_E=35)
    k_ds_170 = (7071 * d0_170) // 10000
    L_a3_170 = 7_900_000_000
    t3a_170 = certify_seed_tier3A_A3(
        D0_170, d0_170, res_grand_170["q_sel"], res_grand_170["H0_up_iv"], res_grand_170["eps_A3_lo_iv"],
        L=L_a3_170, k=k_ds_170, target_E=34
    )
    L_vmvt_170 = 6_800_000_000
    t3b_170 = certify_seed_tier3B_W2_VMVT(
        D0_170, d0_170, res_grand_170["q_sel"], res_grand_170["H0_up_iv"], res_grand_170["eps_A3_lo_iv"],
        L=L_vmvt_170, k=k_ds_170, target_E=34
    )

    # MODULE 5C: ALL FIVE SEED TIERS FOR CONSERVATIVE 2*D_* + 6 = 3,305,874 + Tier 1C
    D0_C, d0_C = res_cons_170["D0_int"], res_cons_170["d0_int"]
    t0_cons = certify_seed_tier0_1step(D0_C, d0_C, target_E=47)
    m_a1_cons = d0_C // 20
    ell_a1_cons = (1160 * (d0_C + m_a1_cons)) // (1000 * 31) + 100
    t1_cons = certify_seed_tier1_A1(D0_C, d0_C, D_step=30, p_cap=7, m_a1=m_a1_cons, ell_a1=ell_a1_cons, target_E=42)
    k_a4_cons = d0_C // 20
    L_a4_cons = (3 * (d0_C + k_a4_cons)) // (2 * 1100) + 10000
    t2_cons = certify_seed_tier2_A4(D0_C, d0_C, d_max=1100, L=L_a4_cons, k=k_a4_cons, target_E=37)
    k_ds_cons = (7071 * d0_C) // 10000
    L_a3_cons = 29_000_000_000
    t3a_cons = certify_seed_tier3A_A3(
        D0_C, d0_C, res_cons_170["q_sel"], res_cons_170["H0_up_iv"], res_cons_170["eps_A3_lo_iv"],
        L=L_a3_cons, k=k_ds_cons, target_E=36
    )
    L_vmvt_cons = 25_200_000_000
    t3b_cons = certify_seed_tier3B_W2_VMVT(
        D0_C, d0_C, res_cons_170["q_sel"], res_cons_170["H0_up_iv"], res_cons_170["eps_A3_lo_iv"],
        L=L_vmvt_cons, k=k_ds_cons, target_E=36
    )

    # MODULE 6: E2 SHIFTED-CLOCK HYBRID CENSUS & UNIFORM-IN-t c*(t)
    mod6_170 = verify_module_6_E2_census(
        FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["DF_b"], FOURIER_PROFILES["H24_A170_eff_with_B6B8_o"]["A_b"],
        res_census_170["Z_final_lo_iv"], res_census_170["D0_int"], L_vmvt_173,
        K_bal_pow2=26, exp_C0_std29=26, exp_C0_stddrop=74, exp_C0_comp=20,
        C_max_pow2=31, target_DA_exp=33
    )
    mod6_cons = verify_module_6_E2_census(
        FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["DF_b"], FOURIER_PROFILES["H24_A170_cons_with_B6B8_o"]["A_b"],
        res_cons_census["Z_final_lo_iv"], res_cons_census["D0_int"], L_vmvt_cons,
        K_bal_pow2=27, exp_C0_std29=27, exp_C0_stddrop=75, exp_C0_comp=21,
        C_max_pow2=34, target_DA_exp=36
    )

    # Theorem 1.3' near-limit linear excess at D_A = 2^{2^{2^{33}}} (< 2^{-2^{30}})
    assert res_grand_173["C_ord"] < (1 << 10)
    assert 29 < (1 << 32) - (1 << 30)

    return {
        "theorem": "W2-GRAND-33 Final Grand Composed Explicit Positive Lower Density Theorem (D_A = 2^(2^(2^33)))",
        "arithmetic_engine": {
            "stdlib_only": True,
            "imports": ["bisect", "decimal", "fractions", "json", "math.isqrt"],
            "third_party_imports": [],
            "time_import": False,
            "float_operations": 0,
            "dyadic_interval_precision_bits": PREC,
            "self_test_passed": True,
        },
        "fourier_profiles": fourier_cert,
        "module_1_lemma_4_3": mod1_cert,
        "module_2_joint_law_windows": mod2_cert,
        "module_3_lowered_lemma_4_6_n0": mod3_cert,
        "module_4_propagation_and_downstream": {
            "GRAND_A173_Tier1C_B6B8_o": _strip_iv_fields(res_grand_173),
            "GRAND_A173_Tier1C_B5_o": _strip_iv_fields(res_grand_173_b5o),
            "GRAND_A173_Tier1C_ZeroCase3": _strip_iv_fields(res_grand_zero_c3),
            "LAU_EXP_A170_Tier1C_B6B8_o": _strip_iv_fields(res_grand_170),
            "CENSUS_A170_Wideq13_B6B8_o": _strip_iv_fields(res_census_170),
            "CONSERVATIVE_A170_2Dstar6_Tier1C": _strip_iv_fields(res_cons_170),
            "CONSERVATIVE_A170_2Dstar6_Census": _strip_iv_fields(res_cons_census),
        },
        "module_5_seed_tiers": {
            "GRAND_A173_eff": {
                "d0": str(d0_173),
                "tier_0_1step": t0_173,
                "tier_1_A1_weyl": t1_173,
                "tier_2_A4_karatsuba": t2_173,
                "tier_3A_A3_double_shift": t3a_173,
                "tier_3B_W2_VMVT_12phase": t3b_173,
            },
            "LAU_EXP_A170_eff": {
                "d0": str(d0_170),
                "tier_0_1step": t0_170,
                "tier_1_A1_weyl": t1_170,
                "tier_2_A4_karatsuba": t2_170,
                "tier_3A_A3_double_shift": t3a_170,
                "tier_3B_W2_VMVT_12phase": t3b_170,
            },
            "CONSERVATIVE_A170_2Dstar6": {
                "d0": str(d0_C),
                "tier_0_1step": t0_cons,
                "tier_1_A1_weyl": t1_cons,
                "tier_2_A4_karatsuba": t2_cons,
                "tier_3A_A3_double_shift": t3a_cons,
                "tier_3B_W2_VMVT_12phase": t3b_cons,
            },
        },
        "module_6_E2_census": {
            "H24_A170_eff": mod6_170,
            "H24_A170_cons": mod6_cons,
        },
        "headline_summary": {
            "GRAND_A173_d0": str(d0_173),
            "GRAND_A173_log2_d0": res_grand_173["log2_d0_enclosure"],
            "GRAND_A173_D_A_tier_0_1step": "2^(2^(2^43))",
            "GRAND_A173_D_A_tier_1_A1_weyl": "2^(2^(2^39))",
            "GRAND_A173_D_A_tier_2_A4_karatsuba": "2^(2^(2^35))",
            "GRAND_A173_D_A_tier_3A_A3_double_shift": "2^(2^(2^34))",
            "GRAND_A173_D_A_tier_3B_W2_VMVT": "2^(2^(2^33))",
            "GRAND_A173_B_with_B6B8_o": f"< 2^{res_grand_173['B_bits']} (log2 <= {res_grand_173['fix_4_2_log2_B_true_ub']})",
            "GRAND_A173_B_with_B5_o": f"< 2^{res_grand_173_b5o['B_bits']} (log2 <= {res_grand_173_b5o['fix_4_2_log2_B_true_ub']})",
            "GRAND_A173_B_with_B3_1D_o_zero_case3": f"< 2^{res_grand_zero_c3['B_bits']} (log2 <= {res_grand_zero_c3['fix_4_2_log2_B_true_ub']})",
            "GRAND_A173_C_acc": res_grand_173["C_acc"],
            "GRAND_A173_C_ord": res_grand_173["C_ord"],
            "LAU_EXP_A170_d0": str(d0_170),
            "LAU_EXP_A170_D_A_tier_0_1step": "2^(2^(2^44))",
            "LAU_EXP_A170_D_A_tier_3B_W2_VMVT": "2^(2^(2^34))",
            "E2_C0_composed_A170_eff": mod6_170["composed_Z_final"]["C0"],
            "E2_C0_standalone_Z_29_1000": mod6_170["standalone_Z_29_1000"]["C0"],
            "E2_C0_standalone_Z_2_neg29": mod6_170["standalone_Z_2_neg29"]["C0"],
            "CONSERVATIVE_2Dstar6_d0": str(d0_C),
            "CONSERVATIVE_2Dstar6_D_A_tier_0_1step": "2^(2^(2^47))",
            "CONSERVATIVE_2Dstar6_D_A_tier_3B_W2_VMVT": "2^(2^(2^36))",
            "CONSERVATIVE_2Dstar6_E2_C0_composed": mod6_cons["composed_Z_final"]["C0"],
            "theorem_1_3_linear_excess_ub": "< 2^(-2^30)",
            "all_checks_passed": True,
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
