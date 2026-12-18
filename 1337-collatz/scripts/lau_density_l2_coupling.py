#!/usr/bin/env python3
"""
W2_stdlib_A6.py — 100% Python 3.10+ stdlib-only exact integer / Fraction /
outward-rounded dyadic-interval deterministic JSON verifier for the audited
A6 L^2 Histogram-Mixing Coupling Theorem:
  - Track B: D_A = 2^{2^{2^{86}}} (exact q=8 window y_*=4412, (19/32, 20/32])
  - Track A: D_A = 2^{2^{2^{87}}} (Lau's unmodified Y_8(6275, [0, 3/4]))
  - Track 0: D_A = 2^{2^{2^{94}}} (Lau's unmodified g=1.01 and Y_8(6275, [0, 3/4]))
All three tracks keep Lau's UNCHANGED Fourier bound (Theorem 14.6: A_b=17/10,
D_F(b)=535450934240100; A_o=21193/10000, D_F(o)=...) and 1-step seed, and
preserve BOTH explicit step bounds (floor(10.46 log(n/t)) ordinary and
floor(3.4881 log(n/t)) accelerated).

Zero third-party imports (only bisect, json, math, fractions).
Zero floating-point literals, operations, or assertions anywhere in the script.
Incorporates ALL 6 audited fixes from W2_audit_A6.md:
  Fix 1: Genuinely nonincreasing Lemma 3.2 table U_fix with U_fix[511] = 43/200 = U_fix(8)
  Fix 2: Explicit D = 1 initialization for Y0_hi (F_{129,8} >= F_{16544,8})
  Fix 3: Full pre-phase deficit sum (1 <= i < j_0) and direct global boundary bounds at j_0
  Fix 4: Full Prop. 6.11 bound INCLUDING cap term 2^{-(R_Jc+1)} at Jc = J1 + 45000 (all tracks)
  Fix 5: Repaired Lemma 8.1(2) (delta_j <= (1/100 + 2^{-480})*D_j + j) & exact Sec. 8 / 6.8 / Census
  Fix 6: Closed-form 15-knot Phase 3 infinite tail (zero fudge factors) & ODE tail induction checks
"""

import bisect
import json
import math
from fractions import Fraction


# =============================================================================
# EXACT 160-BIT OUTWARD-ROUNDED DYADIC INTERVAL ENGINE (100% STDLIB, ZERO FLOAT)
# =============================================================================

PREC = 160          # mantissa precision in bits (~48 decimal digits)
FP_SHIFT = 192      # fixed-point shift for elementary series (~57 decimal digits)
FP_ONE = 1 << FP_SHIFT


def _d_round_dn(m: int, e: int, p: int = PREC) -> tuple[int, int]:
    """Return exact dyadic (m', e') with m'*2^e' <= m*2^e and |m'|.bit_length() <= p."""
    if m == 0:
        return (0, 0)
    bl = abs(m).bit_length()
    if bl > p:
        s = bl - p
        m >>= s  # Python >> is exact floor division for all signs
        e += s
    if m == 0:
        return (0, 0)
    return (m, e)


def _d_round_up(m: int, e: int, p: int = PREC) -> tuple[int, int]:
    """Return exact dyadic (m', e') with m'*2^e' >= m*2^e and |m'|.bit_length() <= p."""
    if m == 0:
        return (0, 0)
    bl = abs(m).bit_length()
    if bl > p:
        s = bl - p
        m = -((-m) >> s)  # exact ceil division for all signs
        e += s
    if m == 0:
        return (0, 0)
    return (m, e)


def _d_cmp(m1: int, e1: int, m2: int, e2: int) -> int:
    """Exact sign of (m1 * 2^e1) - (m2 * 2^e2) in {-1, 0, 1}, O(1) even for huge |e1-e2|."""
    if m1 == 0:
        return 0 if m2 == 0 else (-1 if m2 > 0 else 1)
    if m2 == 0:
        return 1 if m1 > 0 else -1
    if (m1 > 0) != (m2 > 0):
        return 1 if m1 > 0 else -1
    # Same sign: compare top bit positions first
    a1 = abs(m1)
    a2 = abs(m2)
    hi1 = a1.bit_length() + e1
    hi2 = a2.bit_length() + e2
    if hi1 != hi2:
        mag = 1 if hi1 > hi2 else -1
        return mag if m1 > 0 else -mag
    # Top bits match => |e1 - e2| <= max(bl1, bl2), safe to shift
    if e1 >= e2:
        v1 = m1 << (e1 - e2)
        v2 = m2
    else:
        v1 = m1
        v2 = m2 << (e2 - e1)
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
        # |m2 * 2^e2| < 2^(e2 + bl2) < 2^(e1 - PREC - 8)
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
    num = m1 << s
    q, r = divmod(num, m2)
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
    k = math.isqrt(m << s)
    return _d_round_dn(k, (e - s) >> 1)


def _d_sqrt_up(m: int, e: int) -> tuple[int, int]:
    assert m >= 0
    if m == 0:
        return (0, 0)
    s = max(0, 2 * PREC + 6 - m.bit_length())
    if (e - s) & 1:
        s += 1
    v = m << s
    k = math.isqrt(v)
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

    def __init__(self, lm: int, le: int, hm: int, he: int):
        assert _d_cmp(lm, le, hm, he) <= 0, f"Inverted Iv: ({lm}, {le}) > ({hm}, {he})"
        self.lm = lm
        self.le = le
        self.hm = hm
        self.he = he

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
        """Rigorous: self.hi < other.lo."""
        return _d_cmp(self.hm, self.he, other.lm, other.le) < 0

    def le_iv(self, other: "Iv") -> bool:
        """Rigorous: self.hi <= other.lo."""
        return _d_cmp(self.hm, self.he, other.lm, other.le) <= 0

    def gt(self, other: "Iv") -> bool:
        """Rigorous: self.lo > other.hi."""
        return _d_cmp(self.lm, self.le, other.hm, other.he) > 0

    def ge_iv(self, other: "Iv") -> bool:
        """Rigorous: self.lo >= other.hi."""
        return _d_cmp(self.lm, self.le, other.hm, other.he) >= 0

    def contains_frac(self, f: Fraction) -> bool:
        return self.le_frac_lo(f) and self.ge_frac_hi(f)

    def le_frac_lo(self, f: Fraction) -> bool:
        """self.lo <= f"""
        return _d_to_frac(self.lm, self.le) <= f

    def ge_frac_hi(self, f: Fraction) -> bool:
        """self.hi >= f"""
        return _d_to_frac(self.hm, self.he) >= f


def _iv_ln_ratio_ge1(num: int, den: int) -> Iv:
    """
    Exact Iv enclosing ln(num / den) where 1 <= num / den <= 3/2 (so 0 <= u = (num-den)/(num+den) <= 1/5).
    Uses fixed-point scale 2^192 and K = 38 terms: (1/5)^77 < 2^-178.
    """
    assert 0 < den <= num and 2 * num <= 3 * den
    if num == den:
        return Iv(0, 0, 0, 0)
    a = num - den
    b = num + den
    # Exact floor/ceil of u * 2^FP_SHIFT where u = a / b in (0, 1/5]
    u_lo, rem = divmod(a << FP_SHIFT, b)
    u_hi = u_lo + (1 if rem else 0)
    u2_lo = (u_lo * u_lo) >> FP_SHIFT
    u2_hi = ((u_hi * u_hi) >> FP_SHIFT) + 1
    p_lo = u_lo
    p_hi = u_hi
    s_lo = 0
    s_hi = 0
    K = 38
    for j in range(K):
        d = 2 * j + 1
        s_lo += p_lo // d
        s_hi += p_hi // d + 1
        p_lo = (p_lo * u2_lo) >> FP_SHIFT
        p_hi = ((p_hi * u2_hi) >> FP_SHIFT) + 1
    # Exact geometric tail: sum_{j>=K} u^{2j+1}/(2j+1) <= u^{2K+1} / ((2K+1)*(1 - 1/25)) = 25*u^{2K+1} / (24*(2K+1))
    tail_hi = (25 * p_hi) // (24 * (2 * K + 1)) + 1
    lo = _d_round_dn(2 * s_lo, -FP_SHIFT)
    hi = _d_round_up(2 * (s_hi + tail_hi), -FP_SHIFT)
    return Iv(lo[0], lo[1], hi[0], hi[1])


def _compute_ln2_iv() -> Iv:
    """Exact identity: 2 = (4/3)^2 * (9/8), so ln(2) = 2*ln(4/3) + ln(9/8)."""
    return Iv.from_int(2) * _iv_ln_ratio_ge1(4, 3) + _iv_ln_ratio_ge1(9, 8)


def _compute_pi_iv() -> Iv:
    """Exact Machin identity: pi = 16*atan(1/5) - 4*atan(1/239) via alternating series."""
    def atan_inv_q(q: int, terms: int) -> tuple[int, int]:
        # Scale 2^208; alternating series with strictly decreasing terms
        S = 208
        q2 = q * q
        # Compute exact floor/ceil of 2^S / q^{2j+1} cleanly using exact integer powers
        p_q = q
        lo_sum = 0
        hi_sum = 0
        # Even j adds positive term, odd j subtracts term.
        # Stop at odd terms-1 => partial sum after even j is upper bound, after odd j is lower bound.
        # Better: bound every term outward and add tail after K pairs!
        cur_lo = 0
        cur_hi = 0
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
        # Alternating remainder bound: |R_terms| <= 1 / ((2*terms + 1) * q^{2*terms + 1})
        rem_hi = (1 << S) // ((2 * terms + 1) * p_q) + 1
        # If terms is even, next term is positive so true value in [cur, cur + rem_hi]
        # To be unconditionally valid regardless of parity, widen by +/- rem_hi:
        return (cur_lo - rem_hi, cur_hi + rem_hi)

    a5_lo, a5_hi = atan_inv_q(5, 50)      # (1/5)^101 < 2^-234
    a239_lo, a239_hi = atan_inv_q(239, 16)  # (1/239)^33 < 2^-260
    pi_lo = _d_round_dn(16 * a5_lo - 4 * a239_hi, -208)
    pi_hi = _d_round_up(16 * a5_hi - 4 * a239_lo, -208)
    return Iv(pi_lo[0], pi_lo[1], pi_hi[0], pi_hi[1])


LN2_IV = _compute_ln2_iv()
PI_IV = _compute_pi_iv()
INV_LN2_IV = Iv.from_int(1) / LN2_IV


def _iv_ln_dyadic(m: int, e: int) -> Iv:
    """Exact Iv enclosing ln(m * 2^e) for any m > 0, e in Z."""
    assert m > 0
    bl = m.bit_length()
    # Reduce m * 2^e = r * 2^k with r in (3/4, 3/2]
    if 2 * m > (3 << (bl - 1)):
        # r = m / 2^bl in (3/4, 1), so 1/r = 2^bl / m in (1, 4/3) <= 3/2!
        k = e + bl
        ln_r = -_iv_ln_ratio_ge1(1 << bl, m)
    else:
        # r = m / 2^(bl-1) in [1, 3/2]
        k = e + bl - 1
        ln_r = _iv_ln_ratio_ge1(m, 1 << (bl - 1))
    if k == 0:
        return ln_r
    return Iv.from_int(k) * LN2_IV + ln_r


def iv_ln(x: Iv) -> Iv:
    """Exact outward-rounded natural logarithm of positive interval x."""
    assert x.lm > 0, "iv_ln requires strictly positive interval"
    a = _iv_ln_dyadic(x.lm, x.le)
    if x.lm == x.hm and x.le == x.he:
        return a
    b = _iv_ln_dyadic(x.hm, x.he)
    return Iv(a.lm, a.le, b.hm, b.he)


def _iv_exp_unit_nonneg(m: int, e: int) -> Iv:
    """Exact Iv enclosing exp(y) for dyadic y = m * 2^e in [0, 1/16]."""
    assert m >= 0
    if m == 0:
        return Iv(1, 0, 1, 0)
    # y_fp in [0, 2^(FP_SHIFT - 4)]
    if e >= -FP_SHIFT:
        y_lo = m << (FP_SHIFT + e)
        y_hi = y_lo
    else:
        sh = -(FP_SHIFT + e)
        y_lo = m >> sh
        y_hi = -((-m) >> sh)
    assert y_hi <= (FP_ONE >> 4), f"Argument too large for exp_unit: y_hi={y_hi}"
    # Exact positive Taylor series: sum_{j=0}^{31} y^j / j! + R_32
    t_lo = FP_ONE
    t_hi = FP_ONE
    s_lo = FP_ONE
    s_hi = FP_ONE
    K = 32
    for j in range(1, K):
        t_lo = (t_lo * y_lo) // (j * FP_ONE)
        t_hi = (t_hi * y_hi) // (j * FP_ONE) + 1
        s_lo += t_lo
        s_hi += t_hi
    # Next term <= t_hi * y_hi / (K * FP_ONE) + 1; since y / (K+1) < 1/512, tail <= 2 * next_term
    nxt_hi = (t_hi * y_hi) // (K * FP_ONE) + 1
    s_hi += 2 * nxt_hi
    lo = _d_round_dn(s_lo, -FP_SHIFT)
    hi = _d_round_up(s_hi, -FP_SHIFT)
    return Iv(lo[0], lo[1], hi[0], hi[1])


def _iv_exp_dyadic(m: int, e: int) -> Iv:
    """Exact Iv enclosing exp(m * 2^e) for any dyadic m * 2^e."""
    if m == 0:
        return Iv(1, 0, 1, 0)
    # Fast exact underflow enclosure for x < -10000: since e > 2, 0 < exp(x) < 2^-10000
    if _d_cmp(m, e, -10000, 0) < 0:
        return Iv(0, 0, 1, -10000)
    # Range reduction: x = k * ln(2) + r with |r| < 0.36
    x_iv = Iv.from_dyadic(m, e)
    k_iv = x_iv * INV_LN2_IV
    # Pick integer k near k_iv midpoint (floor(k_iv.lo + 1/2))
    half_iv = Iv(1, -1, 1, -1)
    k = (k_iv + half_iv).floor_lo_int()
    r_iv = x_iv - Iv.from_int(k) * LN2_IV
    # Halve by 16 so |r/16| <= 1/16 (assert |r| <= 1)
    r4 = Iv(r_iv.lm, r_iv.le - 4, r_iv.hm, r_iv.he - 4)
    assert _d_cmp(r4.hm, r4.he, 1, -4) <= 0 and _d_cmp(r4.lm, r4.le, -1, -4) >= 0

    def exp_small_point(pm: int, pe: int) -> Iv:
        if pm >= 0:
            v = _iv_exp_unit_nonneg(pm, pe)
        else:
            v = Iv.from_int(1) / _iv_exp_unit_nonneg(-pm, pe)
        # Square 4 times: exp(16 * p)
        v = v.sq().sq().sq().sq()
        return v

    e_lo = exp_small_point(r4.lm, r4.le)
    e_hi = exp_small_point(r4.hm, r4.he)
    return Iv(e_lo.lm, e_lo.le + k, e_hi.hm, e_hi.he + k)


def iv_exp(x: Iv) -> Iv:
    """Exact outward-rounded exponential of interval x."""
    a = _iv_exp_dyadic(x.lm, x.le)
    if x.lm == x.hm and x.le == x.he:
        return a
    b = _iv_exp_dyadic(x.hm, x.he)
    return Iv(a.lm, a.le, b.hm, b.he)


def iv_pow_int(x: Iv, n: int) -> Iv:
    """Exact integer power for positive interval x."""
    if n == 0:
        return Iv(1, 0, 1, 0)
    if n < 0:
        return Iv.from_int(1) / iv_pow_int(x, -n)
    res = Iv(1, 0, 1, 0)
    base = x
    k = n
    while k:
        if k & 1:
            res = res * base
        k >>= 1
        if k:
            base = base.sq()
    return res


def iv_pow_frac(x: Iv, q: Fraction) -> Iv:
    """Exact outward-rounded rational power x^q for strictly positive interval x."""
    assert x.lm > 0
    if q.denominator == 1:
        return iv_pow_int(x, q.numerator)
    if q == Fraction(1, 2):
        return x.sqrt()
    if q == Fraction(1, 4):
        return x.sqrt().sqrt()
    return iv_exp(Iv.from_frac(q) * iv_ln(x))


def iv_log2(x: Iv) -> Iv:
    return iv_ln(x) / LN2_IV


def fmt_frac_dec(f: Fraction, digits: int, round_up: bool) -> str:
    """Exact decimal formatting of a Fraction with explicit outward rounding (zero float!)."""
    neg = f < 0
    af = -f if neg else f
    scale = 10 ** digits
    num = af.numerator * scale
    den = af.denominator
    q, r = divmod(num, den)
    # Outward: if neg and not round_up (round toward -inf) -> round magnitude UP;
    #          if not neg and round_up (round toward +inf) -> round magnitude UP.
    need_mag_up = (not neg and round_up) or (neg and not round_up)
    if need_mag_up and r != 0:
        q += 1
    int_part, frac_part = divmod(q, scale)
    sign = "-" if (neg and q != 0) else ""
    if digits == 0:
        return f"{sign}{int_part}"
    return f"{sign}{int_part}.{frac_part:0{digits}d}"


def fmt_iv_lo(x: Iv, digits: int = 8) -> str:
    return fmt_frac_dec(_d_to_frac(x.lm, x.le), digits, round_up=False)


def fmt_iv_hi(x: Iv, digits: int = 8) -> str:
    return fmt_frac_dec(_d_to_frac(x.hm, x.he), digits, round_up=True)


def fmt_iv_sci_hi(x: Iv, sig: int = 6) -> str:
    """Exact scientific-notation upper bound string for positive Iv (zero float!)."""
    assert x.hm >= 0
    if x.hm == 0:
        return "0"
    f = _d_to_frac(x.hm, x.he)
    # Find integer exponent e10 such that 10^e10 <= f < 10^(e10+1)
    # Use bit_length estimate: log10(2) ~ 30103/100000
    bl_num = f.numerator.bit_length()
    bl_den = f.denominator.bit_length()
    e10 = ((bl_num - bl_den) * 30103) // 100000
    while f < (Fraction(10 ** e10, 1) if e10 >= 0 else Fraction(1, 10 ** (-e10))):
        e10 -= 1
    while f >= (Fraction(10 ** (e10 + 1), 1) if e10 + 1 >= 0 else Fraction(1, 10 ** (-(e10 + 1)))):
        e10 += 1
    mant = f * (Fraction(1, 10 ** e10) if e10 >= 0 else Fraction(10 ** (-e10), 1))
    s = fmt_frac_dec(mant, sig - 1, round_up=True)
    # Handle carry 10.00000
    if s.startswith("10."):
        e10 += 1
        s = "1." + "0" * (sig - 1)
    return f"{s}e{e10:+d}"


def fmt_iv_sci_lo(x: Iv, sig: int = 6) -> str:
    """Exact scientific-notation lower bound string for strictly positive Iv (zero float!)."""
    assert x.lm > 0
    f = _d_to_frac(x.lm, x.le)
    bl_num = f.numerator.bit_length()
    bl_den = f.denominator.bit_length()
    e10 = ((bl_num - bl_den) * 30103) // 100000
    while f < (Fraction(10 ** e10, 1) if e10 >= 0 else Fraction(1, 10 ** (-e10))):
        e10 -= 1
    while f >= (Fraction(10 ** (e10 + 1), 1) if e10 + 1 >= 0 else Fraction(1, 10 ** (-(e10 + 1)))):
        e10 += 1
    mant = f * (Fraction(1, 10 ** e10) if e10 >= 0 else Fraction(10 ** (-e10), 1))
    s = fmt_frac_dec(mant, sig - 1, round_up=False)
    return f"{s}e{e10:+d}"


def self_test_iv_engine() -> None:
    """Verify exact outward-rounded interval invariants against known 30-digit constants."""
    assert PI_IV.gt(Iv.from_frac(Fraction(31415926535897932384626433832795, 10 ** 31)))
    assert PI_IV.lt(Iv.from_frac(Fraction(31415926535897932384626433832796, 10 ** 31)))
    assert LN2_IV.gt(Iv.from_frac(Fraction(69314718055994530941723212145817, 10 ** 32)))
    assert LN2_IV.lt(Iv.from_frac(Fraction(69314718055994530941723212145818, 10 ** 32)))
    e1 = iv_exp(Iv.from_int(1))
    assert e1.gt(Iv.from_frac(Fraction(27182818284590452353602874713526, 10 ** 31)))
    assert e1.lt(Iv.from_frac(Fraction(27182818284590452353602874713527, 10 ** 31)))
    # Check e > 2 (used for exact underflow bound exp(x) < 2^-10000 for x < -10000)
    assert e1.gt(Iv.from_int(2))
    # Round-trip exp(ln(3)) contains 3 and sqrt(2)^2 contains 2
    rt3 = iv_exp(iv_ln(Iv.from_int(3)))
    assert rt3.contains_frac(Fraction(3, 1))
    assert (rt3.hi_iv() - rt3.lo_iv()).lt(Iv.pow2(-140))
    sq2 = Iv.from_int(2).sqrt().sq()
    assert sq2.contains_frac(Fraction(2, 1))
    assert (sq2.hi_iv() - sq2.lo_iv()).lt(Iv.pow2(-150))
    # Negative exponent check
    prod = iv_exp(Iv.from_int(-1000)) * iv_exp(Iv.from_int(1000))
    assert prod.contains_frac(Fraction(1, 1))
    # Verify Lau's (8.1) log bounds: 287682/10^6 < log(4/3), log 2 < 347/500 < 7/10, log 2 > 693147/10^6
    ln43 = iv_ln(Iv.from_frac(Fraction(4, 3)))
    assert ln43.gt(Iv.from_frac(Fraction(287682, 10 ** 6)))
    assert LN2_IV.lt(Iv.from_frac(Fraction(347, 500)))
    assert LN2_IV.gt(Iv.from_frac(Fraction(693147, 10 ** 6)))
    assert LN2_IV.lt(Iv.from_frac(Fraction(693147181, 10 ** 9)))


# =============================================================================
# SECTION 0: EXACT ELEMENTARY CONSTANTS & LAU BASELINE
# =============================================================================

assert 3 ** 15601 < 2 ** 24727
assert 3 ** 15601 > 2 ** 24726
LOG2_3_HI = Fraction(24727, 15601)

assert 3 ** 100000 > 2 ** 158496
LOG2_3_LO = Fraction(158496, 100000)

assert 3 ** 200 < 2 ** 317  # Used in Lau eq. (7.2) & (8.4)

# Exact Lau Fourier constants (Theorem 14.6, Definition A.5, Lemma A.6 — UNCHANGED)
DF_B = 535450934240100
A_B = Fraction(17, 10)
a_B = Fraction(29, 20)
DF_O = 2520129694230262480456458703308924761123561210
A_O = Fraction(21193, 10000)
a_O = Fraction(18693, 10000)

IV_DF_B = Iv.from_int(DF_B)
IV_LN_DF_B = iv_ln(IV_DF_B)
IV_A_B = Iv.from_frac(A_B)
IV_LN_40_39 = iv_ln(Iv.from_frac(Fraction(40, 39)))
IV_C_HI = Iv.from_frac(Fraction(21505, 10000))
IV_C_ALL = Iv.from_frac(Fraction(22105, 10000))
IV_LN_8_CALL = iv_ln(Iv.from_int(8) / IV_C_ALL)
IV_LN_8 = Iv.from_int(3) * LN2_IV
IV_LN_203_8 = iv_ln(Iv.from_frac(Fraction(203, 800)))
IV_LN_101001_100000 = iv_ln(Iv.from_frac(Fraction(101001, 100000)))
IV_LN_101_100 = iv_ln(Iv.from_frac(Fraction(101, 100)))


# =============================================================================
# SECTION 1 (FIX 1): GENUINELY NONINCREASING EXACT FRACTION PROOF OF LEMMA 3.2
# =============================================================================

def verify_lemma_3_2_fix1() -> dict:
    """
    Fix 1 (W2_audit_A6.md): Construct U_fix on [0, 8) (512 bins of width 1/64)
    over exact denominator 200 * 2^56 with U_fix[511] == 43/200 == U_fix(8),
    constructed in pure integer arithmetic and verified in pure exact Fraction
    arithmetic across ALL 5 conditions (global monotonicity, B, C, 40-term D, Lau (4.7)).
    """
    TAIL_STEP = 64
    TAIL_BINS = 8 * TAIL_STEP  # 512
    TAIL_SCALE = 1 << 56
    FIX_DEN = 200 * TAIL_SCALE
    MIN_NUM = 43 * TAIL_SCALE  # = (43/200) * FIX_DEN = U_fix(8) * FIX_DEN
    C_TAIL = Fraction(43, 20)
    C_ALL = Fraction(221, 100)

    # Precompute exact integer caps for Condition B (k >= 5*64): floor((43/20)/((k+1)/64 + 2) * FIX_DEN)
    cap_B = [FIX_DEN] * TAIL_BINS
    for k in range(5 * TAIL_STEP, TAIL_BINS):
        # (43/20) / ((k+1+128)/64) = (43 * 64) / (20 * (k + 129))
        cap_B[k] = (43 * 64 * FIX_DEN) // (20 * (k + 129))
    assert cap_B[TAIL_BINS - 1] == MIN_NUM  # exact equality at k = 511!

    # Precompute exact transitions for k in 0..511, a in 1..40:
    # y = (2^a * k/64 - 1)/3 = (2^a * k - 64) / (3 * 64).
    # y <= 0 <=> 2^a * k <= 64
    # y >= 8 <=> 2^a * k - 64 >= 3 * 512 = 1536 <=> 2^a * k >= 1600
    # Otherwise idx = floor(y * 64) = (2^a * k - 64) // 3 in 0..511!
    trans = []
    tail_add_num = (FIX_DEN + (1 << 40) - 1) >> 40  # exact ceil(FIX_DEN * 2^-40)
    for k in range(TAIL_BINS):
        row = []
        const_sum = tail_add_num
        for a in range(1, 41):
            num_y = (k << a) - 64
            mask = (1 << a) - 1
            if num_y <= 0:
                const_sum += (FIX_DEN + mask) >> a
            elif num_y >= 1536:
                # U(y) = (43/20) / (num_y/192 + 2) = (43 * 192) / (20 * (num_y + 384))
                # Contribution 2^-a * U(y) * FIX_DEN rounded UP:
                cn = 43 * 192 * FIX_DEN
                cd = (20 * (num_y + 384)) << a
                const_sum += (cn + cd - 1) // cd
            else:
                idx = num_y // 3
                row.append((a, mask, idx))
        trans.append((const_sum, row))

    # Pure integer fixed-point iteration to find a tight super-solution clamped >= MIN_NUM
    T = [max(MIN_NUM, cap_B[k]) for k in range(TAIL_BINS)]
    for _ in range(200):
        nT = [0] * TAIL_BINS
        for k in range(TAIL_BINS):
            s, row = trans[k]
            for a, mask, idx in row:
                s += (T[idx] + mask) >> a
            if s > FIX_DEN:
                s = FIX_DEN
            if s < MIN_NUM:
                s = MIN_NUM
            nT[k] = s
        # Enforce nonincreasing from right to left so nT[k] >= nT[k+1] >= MIN_NUM
        for k in range(TAIL_BINS - 2, -1, -1):
            if nT[k] < nT[k + 1]:
                nT[k] = nT[k + 1]
        T = nT

    # Add tiny margin (+ 1/10000 relative) capped by Condition B & FIX_DEN, then fixpoint-relax upward!
    T = [min(cap_B[k], max(MIN_NUM, T[k] + T[k] // 10000)) for k in range(TAIL_BINS)]
    T[0] = FIX_DEN
    T[TAIL_BINS - 1] = MIN_NUM
    for k in range(TAIL_BINS - 2, -1, -1):
        if T[k] < T[k + 1]:
            T[k] = T[k + 1]

    # Exact relaxation pass (ensuring exact inequality holds at every bin, still <= cap_B)
    for _ in range(50):
        changed = False
        for k in range(TAIL_BINS):
            s, row = trans[k]
            for a, mask, idx in row:
                s += (T[idx] + mask) >> a
            if s > T[k]:
                T[k] = s
                changed = True
        for k in range(TAIL_BINS - 2, -1, -1):
            if T[k] < T[k + 1]:
                T[k] = T[k + 1]
                changed = True
        if not changed:
            break

    # NOW VERIFY ALL 5 CONDITIONS IN 100% PURE EXACT FRACTION ARITHMETIC!
    U_fix = [Fraction(T[k], FIX_DEN) for k in range(TAIL_BINS)]

    def eval_U_fix(y_frac: Fraction) -> Fraction:
        if y_frac <= 0:
            return Fraction(1, 1)
        if y_frac >= 8:
            return C_TAIL / (y_frac + 2)
        return U_fix[int(y_frac * TAIL_STEP)]

    # Condition A: Globally nonincreasing on ALL of R: 1 = U_fix[0] >= ... >= U_fix[511] == 43/200 == U_fix(8)
    assert U_fix[0] == Fraction(1, 1)
    for k in range(1, TAIL_BINS):
        assert U_fix[k] <= U_fix[k - 1], f"Monotonicity failed at k={k}"
    assert U_fix[TAIL_BINS - 1] == Fraction(43, 200), "Monotonicity across x = 8 failed!"
    assert U_fix[TAIL_BINS - 1] == C_TAIL / (Fraction(8, 1) + 2)

    # Condition B: For all k in [5*64, 512), U_fix[k] <= (43/20)/((k+1)/64 + 2)
    for k in range(5 * TAIL_STEP, TAIL_BINS):
        assert U_fix[k] <= C_TAIL / (Fraction(k + 1, TAIL_STEP) + 2), f"Cond B failed at k={k}"

    # Condition C: For all k in [0, 512), U_fix[k] <= (221/100)/((k+1)/64 + 2)
    for k in range(TAIL_BINS):
        assert U_fix[k] <= C_ALL / (Fraction(k + 1, TAIL_STEP) + 2), f"Cond C failed at k={k}"

    # Condition D: Exact 40-term recursion for ALL k in [0, 512)
    min_slack = Fraction(1, 1)
    for k in range(TAIL_BINS):
        xk = Fraction(k, TAIL_STEP)
        s = Fraction(1, 1 << 40)
        for a in range(1, 41):
            s += Fraction(1, 1 << a) * eval_U_fix((Fraction(1 << a, 1) * xk - 1) / 3)
        slack = U_fix[k] - s
        assert slack >= 0, f"Cond D failed at k={k}"
        if slack < min_slack:
            min_slack = slack

    # Condition E: Exact Lau eq. (4.7) for x >= 8 (and x >= 5): 14*x^2 - 45*x - 50 >= 0
    assert 14 * 25 - 45 * 5 - 50 >= 0 and 28 * 5 - 45 > 0
    # Verify (2^a * x - 1)/3 >= 5 for x >= 8, a >= 1: (2*8 - 1)/3 = 5
    assert (2 * 8 - 1) == 3 * 5

    return {
        "bins": TAIL_BINS,
        "denominator": "200 * 2^56",
        "U_fix_0": str(U_fix[0]),
        "U_fix_511": str(U_fix[TAIL_BINS - 1]),
        "U_fix_8": str(C_TAIL / 10),
        "globally_nonincreasing": True,
        "tail_bound_x_ge_5": "(43/20)/(x+2)",
        "global_bound_x_ge_0": "(221/100)/(x+2)",
        "lau_eq_4_7_verified": True,
        "min_recursion_slack_ge_0": True,
    }


# =============================================================================
# SECTION 2 (FIX 2): EXACT STDLIB INT64 DP FOR q = 8 JOINT-LAW WINDOW
# =============================================================================

def verify_q8_window_fix2() -> tuple[Fraction, dict]:
    """
    Fix 2 (W2_audit_A6.md): Pure-stdlib exact int64 DP (scale 2^56, G=2325 grid points)
    starting Y0_hi EXPLICITLY at D = 1 (Y0_hi[0] = 0, Y0_hi[1:] = 2^56), running 120 sweeps
    (D = 121) plus 8 propagation levels (F_{129, 8} >= F_{16544, 8}).
    Uses exact backward-reachable DAG memoization for q = 1..8 (bit-for-bit identical
    to the full (3^q, G) table, ~100x faster in pure Python!).
    """
    # Exact rational grid: 0..1024 (step 1/256) + geometric (65/64)^m for m=1..1300
    grid_num = list(range(1025))
    cur_f = Fraction(1024, 1)
    for _ in range(1, 1301):
        cur_f = cur_f * Fraction(65, 64)
        nk = int(cur_f + Fraction(1, 2))
        assert nk > grid_num[-1]
        grid_num.append(nk)
    G = len(grid_num)
    assert G == 2325
    assert Fraction(grid_num[-1], 256) > 10 ** 9

    J_SCALE = 1 << 56
    assert J_SCALE * 64 < (1 << 63) - 1  # strict int64 safety
    A_MAX = 48
    grid_num_3 = [3 * v for v in grid_num]

    # Precompute exact integer index maps for a = 1..A_MAX, k = 0..G-1
    pre_pos = [[False] * G for _ in range(A_MAX)]
    pre_ilo = [[0] * G for _ in range(A_MAX)]
    pre_ihi = [[0] * G for _ in range(A_MAX)]
    pre_abv_lo = [[False] * G for _ in range(A_MAX)]
    pre_abv_hi = [[False] * G for _ in range(A_MAX)]
    pre_tail_lo = [[0] * G for _ in range(A_MAX)]

    for a in range(1, A_MAX + 1):
        am1 = a - 1
        p2 = 1 << a
        pos_row = pre_pos[am1]
        ilo_row = pre_ilo[am1]
        ihi_row = pre_ihi[am1]
        abv_lo_row = pre_abv_lo[am1]
        abv_hi_row = pre_abv_hi[am1]
        tail_lo_row = pre_tail_lo[am1]
        for k in range(G):
            rhs = p2 * grid_num[k] - 256
            if rhs <= 0:
                continue
            pos_row[k] = True
            j_lo = bisect.bisect_right(grid_num_3, rhs) - 1
            if j_lo >= G - 1:
                abv_lo_row[k] = True
                ilo_row[k] = G - 1
                num_sub = 43 * 768 * J_SCALE
                den_sub = 20 * (rhs + 1536)
                ceil_sub = (num_sub + den_sub - 1) // den_sub
                v_t = J_SCALE - ceil_sub
                tail_lo_row[k] = v_t if v_t > 0 else 0
            else:
                ilo_row[k] = j_lo
            j_hi = bisect.bisect_left(grid_num_3, rhs)
            if j_hi >= G:
                abv_hi_row[k] = True
                ihi_row[k] = G - 1
            else:
                ihi_row[k] = j_hi

    # Step 2a: Exact level-0 lower bound Y0_lo (from proven Lemma 3.2: 43/20 for x>=5, 221/100 for x<5)
    base_lo = [0] * G
    for k in range(G):
        c_num, c_den = (43, 20) if grid_num[k] >= 5 * 256 else (221, 100)
        den_sub = c_den * (grid_num[k] + 512)
        ceil_sub = (256 * c_num * J_SCALE + den_sub - 1) // den_sub
        v = J_SCALE - ceil_sub
        base_lo[k] = v if v > 0 else 0

    # Pre-group transitions per k for fast pure-Python sweeps
    lo_active = [[] for _ in range(G)]
    lo_abv = [[] for _ in range(G)]
    for k in range(G):
        act = lo_active[k]
        abv = lo_abv[k]
        for a in range(1, A_MAX + 1):
            am1 = a - 1
            if not pre_pos[am1][k]:
                continue
            if pre_abv_lo[am1][k]:
                abv.append((a, pre_tail_lo[am1][k]))
            else:
                act.append((a, pre_ilo[am1][k]))

    Y0_lo = list(base_lo)
    y0_lo_sweeps = 0
    for sweep in range(1, 161):
        y0_lo_sweeps = sweep
        y_last = Y0_lo[G - 1]
        new_Y0 = [0] * G
        prev_val = 0
        changed = False
        for k in range(G):
            acc = 0
            for a, ilo in lo_active[k]:
                acc += Y0_lo[ilo] >> a
            for a, tlo in lo_abv[k]:
                acc += (y_last if y_last >= tlo else tlo) >> a
            v = Y0_lo[k]
            if acc > v:
                v = acc
            if prev_val > v:
                v = prev_val
            new_Y0[k] = v
            prev_val = v
            if v != Y0_lo[k]:
                changed = True
        Y0_lo = new_Y0
        if not changed:
            break

    # Explicitly verify stationary inequality for Y0_lo at every k in 0..G-1
    assert Y0_lo[0] >= 0
    for k in range(1, G):
        assert Y0_lo[k - 1] <= Y0_lo[k]
    y_last = Y0_lo[G - 1]
    for k in range(G):
        acc = 0
        for a, ilo in lo_active[k]:
            acc += Y0_lo[ilo] >> a
        for a, tlo in lo_abv[k]:
            acc += (y_last if y_last >= tlo else tlo) >> a
        assert Y0_lo[k] <= (base_lo[k] if base_lo[k] >= acc else acc)

    # Step 2b (FIX 2): Exact level-0 upper bound Y0_hi starting EXPLICITLY at D = 1!
    # For D = 1: off(W_<=1) = 2^{-a_1} > 0, so F_{1,0}(0, 0) = 0 and F_{1,0}(0, x) <= 1 for x > 0.
    # For every D >= 1 and p_x <= 0 (rhs <= 0), F_{D,0}(0, p_x) = 0 identically!
    Y0_hi = [0] + [J_SCALE] * (G - 1)
    tail_hi_add = (J_SCALE + (1 << A_MAX) - 1) >> A_MAX
    hi_const = [tail_hi_add] * G
    hi_active = [[] for _ in range(G)]
    for k in range(1, G):
        c_val = tail_hi_add
        act = hi_active[k]
        for a in range(1, A_MAX + 1):
            am1 = a - 1
            if not pre_pos[am1][k]:
                continue
            mask = (1 << a) - 1
            if pre_abv_hi[am1][k]:
                c_val += (J_SCALE + mask) >> a
            else:
                act.append((a, mask, pre_ihi[am1][k]))
        hi_const[k] = c_val

    for _ in range(120):
        new_hi = [0] * G
        prev_val = 0
        for k in range(1, G):
            acc = hi_const[k]
            for a, mask, ihi in hi_active[k]:
                acc += (Y0_hi[ihi] + mask) >> a
            if acc > J_SCALE:
                acc = J_SCALE
            if prev_val > acc:
                acc = prev_val
            new_hi[k] = acc
            prev_val = acc
        Y0_hi = new_hi

    for k in range(G):
        assert Y0_lo[k] <= Y0_hi[k], f"Y0_lo > Y0_hi at k={k}"

    # Step 2c: Exact mu_hi for ALL q = 0..8 (fast: ~157k integer ops)
    mu_hi_levels = [[J_SCALE]]
    tail_q_by_r = {}
    for r, a0 in ((2, 1), (1, 2)):
        a_end = a0
        while a_end <= A_MAX:
            a_end += 2
        tail_q_by_r[r] = (J_SCALE + (1 << (a_end - 2)) - 1) >> (a_end - 2)

    for q in range(1, 9):
        M = 3 ** q
        Mprev = 3 ** (q - 1)
        prev_mu = mu_hi_levels[q - 1]
        cur_mu = [0] * M
        mod3M = 3 * Mprev
        for r, a0 in ((2, 1), (1, 2)):
            a_list = list(range(a0, A_MAX + 1, 2))
            p2_list = [(1 << a) % mod3M for a in a_list]
            mask_list = [(1 << a) - 1 for a in a_list]
            tq = tail_q_by_r[r]
            for y in range(r, M, 3):
                acc = tq
                for a, p2, mask in zip(a_list, p2_list, mask_list):
                    py = ((p2 * y - 1) // 3) % Mprev
                    acc += (prev_mu[py] + mask) >> a
                assert acc <= J_SCALE, f"mu_hi overflowed J_SCALE at q={q}, y={y}"
                cur_mu[y] = acc
        mu_hi_levels.append(cur_mu)

    # Precompute a-step tables per (q, r) for exact backward-reachable DAG evaluation
    step_meta = {}
    for q in range(1, 9):
        Mprev = 3 ** (q - 1)
        mod3M = 3 * Mprev
        for r, a0 in ((2, 1), (1, 2)):
            items = []
            for a in range(a0, A_MAX + 1, 2):
                items.append((a, a - 1, (1 << a) % mod3M, (1 << a) - 1))
            step_meta[(q, r)] = (Mprev, tail_q_by_r[r], items)

    memo_lo: dict[tuple[int, int, int], int] = {}
    memo_hi: dict[tuple[int, int, int], int] = {}

    def eval_lo(q: int, y: int, k: int) -> int:
        if q == 0:
            return Y0_lo[k]
        key = (q, y, k)
        res = memo_lo.get(key)
        if res is not None:
            return res
        r = y % 3
        if r == 0 or k == 0:
            memo_lo[key] = 0
            return 0
        Mprev, _, items = step_meta[(q, r)]
        acc = 0
        for a, am1, p2, _ in items:
            if pre_pos[am1][k]:
                py = ((p2 * y - 1) // 3) % Mprev
                acc += eval_lo(q - 1, py, pre_ilo[am1][k]) >> a
        memo_lo[key] = acc
        return acc

    def eval_hi(q: int, y: int, k: int) -> int:
        if q == 0:
            return Y0_hi[k]
        key = (q, y, k)
        res = memo_hi.get(key)
        if res is not None:
            return res
        r = y % 3
        if r == 0 or k == 0:
            memo_hi[key] = 0
            return 0
        Mprev, tq, items = step_meta[(q, r)]
        prev_mu = mu_hi_levels[q - 1]
        acc = tq
        for a, am1, p2, mask in items:
            if pre_pos[am1][k]:
                py = ((p2 * y - 1) // 3) % Mprev
                if pre_abv_hi[am1][k]:
                    v = prev_mu[py]
                else:
                    v = eval_hi(q - 1, py, pre_ihi[am1][k])
                acc += (v + mask) >> a
        memo_hi[key] = acc
        return acc

    # Evaluate target nodes at q = 8 and check enclosure lo <= hi at every shared node!
    y4412_hi160 = eval_lo(8, 4412, 160)
    y4412_lo152 = eval_hi(8, 4412, 152)
    y4412_hi160_ub = eval_hi(8, 4412, 160)
    y4412_lo152_lb = eval_lo(8, 4412, 152)
    assert y4412_hi160 <= y4412_hi160_ub
    assert y4412_lo152_lb <= y4412_lo152

    y6275_lo192 = eval_lo(8, 6275, 192)
    y6275_hi192 = eval_hi(8, 6275, 192)
    assert y6275_lo192 <= y6275_hi192

    # Also verify lo <= hi at every node that appears in both memo_lo and memo_hi!
    for key, v_lo in memo_lo.items():
        v_hi = memo_hi.get(key)
        if v_hi is not None:
            assert v_lo <= v_hi, f"Enclosure inverted at {key}"

    M8 = 3 ** 8  # 6561
    # Check Lau's y = 6275, [0, 3/4] = [0, 192/256]
    lau_6275_lo = Fraction(y6275_lo192 * M8, J_SCALE)
    lau_6275_hi = Fraction(y6275_hi192 * M8, J_SCALE)
    M0_lau_exact = Fraction(M8 * 617014680840434, 1 << 62)
    assert lau_6275_lo <= M0_lau_exact <= lau_6275_hi

    # Certify Track B window: y_* = 4412, (19/32, 20/32] = (152/256, 160/256]
    diff_4412 = y4412_hi160 - y4412_lo152
    assert diff_4412 > 0
    M0_4412_exact = Fraction(diff_4412 * M8, J_SCALE)
    W_4412 = Fraction(1, 32)
    dens_4412 = M0_4412_exact / W_4412
    assert M0_4412_exact >= Fraction(85202, 1000000)
    assert dens_4412 >= Fraction(272647, 100000)

    info = {
        "grid_points": G,
        "scale_pow2": 56,
        "A_max": A_MAX,
        "y0_lo_sweeps_to_stationary": y0_lo_sweeps,
        "y0_hi_init_D": 1,
        "y0_hi_sweeps": 120,
        "certified_for_D_ge": 129,
        "delta_0": 16544,
        "dag_lo_nodes_evaluated": len(memo_lo),
        "dag_hi_nodes_evaluated": len(memo_hi),
        "lau_y6275_interval": "[0, 3/4]",
        "lau_y6275_M0_enclosure_dec": [
            fmt_frac_dec(lau_6275_lo, 8, round_up=False),
            fmt_frac_dec(lau_6275_hi, 8, round_up=True),
        ],
        "lau_y6275_paper_value_inside_enclosure": True,
        "track_b_y_star": 4412,
        "track_b_interval": "(19/32, 20/32]",
        "track_b_width": "1/32",
        "track_b_Yq_lo_4412_160": y4412_hi160,
        "track_b_Yq_hi_4412_152": y4412_lo152,
        "track_b_diff": diff_4412,
        "track_b_M0_lo_exact": f"{M0_4412_exact.numerator}/{M0_4412_exact.denominator}",
        "track_b_M0_lo_dec_lo": fmt_frac_dec(M0_4412_exact, 8, round_up=False),
        "track_b_density_lo_dec_lo": fmt_frac_dec(dens_4412, 6, round_up=False),
    }
    return M0_4412_exact, info


# =============================================================================
# SECTION 3: EXACT LEMMA 3.3, 3.4, 3.5, PROP 3.6, AND CHERNOFF DEFICIT
# =============================================================================

def verify_lemma_3_4_and_3_5_unit_checks() -> dict:
    """
    Exact brute-force check of Lemma 3.4 on n = 4, 5, 6 (150 exact Fraction pairs)
    and exact dyadic-interval check of Lemma 3.5 on N = 1..200.
    """
    total_34 = 0
    for n in (4, 5, 6):
        pow3 = 3 ** n
        N = pow3.bit_length() - 1
        assert (1 << N) < pow3 < (1 << (N + 1))
        by_d = [[] for _ in range(N + 1)]
        for mask in range(1 << N):
            d = mask.bit_count()
            val = 0
            p3 = 1
            mm = mask
            while mm:
                lsb = mm & -mm
                s = lsb.bit_length()
                val += p3 << (N - s)
                p3 *= 3
                mm ^= lsb
            by_d[d].append(val)
        inv2N = pow(1 << N, -1, pow3)
        for d in range(N + 1):
            vals = by_d[d]
            assert len(vals) == len(set(vals))
            for X_num, X_den in ((1, 2), (1, 1), (2, 1), (5, 1), (20, 1), (1000, 1)):
                thresh = X_num << N
                counts: dict[int, int] = {}
                sum_val = 0
                for v in vals:
                    if v * X_den < thresh:
                        res = (v * inv2N) % pow3
                        counts[res] = counts.get(res, 0) + 1
                        sum_val += v
                lhs = Fraction(pow3 * sum(c * c for c in counts.values()), 1 << (2 * N))
                rhs = Fraction(2 * sum_val, 1 << (2 * N)) + Fraction(2 * len(vals), 1 << N)
                assert lhs <= rhs
                total_34 += 1

    # Lemma 3.5: sum_{d=0}^N sqrt(C(N,d)/2^N) <= (sqrt(2*pi*N) + sqrt(2))^{1/2} for N = 1..200
    max_ratio = Iv.from_int(0)
    sqrt2_iv = Iv.from_int(2).sqrt()
    two_pi_iv = Iv.from_int(2) * PI_IV
    for N in range(1, 201):
        s_iv = Iv.from_int(0)
        for d in range(N + 1):
            p_d = Iv.from_dyadic(math.comb(N, d), -N)
            s_iv = s_iv + p_d.sqrt()
        ub_iv = ((two_pi_iv * Iv.from_int(N)).sqrt() + sqrt2_iv).sqrt()
        assert s_iv.le_iv(ub_iv), f"Lemma 3.5 failed at N={N}"
        ratio = s_iv / ub_iv
        if _d_cmp(ratio.hm, ratio.he, max_ratio.hm, max_ratio.he) > 0:
            max_ratio = ratio

    assert max_ratio.lt(Iv.from_int(1))
    return {
        "lemma_3_4_bruteforce_n4_n5_n6_checks": total_34,
        "lemma_3_4_all_passed": True,
        "lemma_3_5_N_range": [1, 200],
        "lemma_3_5_max_ratio_ub": fmt_iv_hi(max_ratio, 8),
        "lemma_3_5_all_passed": True,
    }


def verify_lemma_4_6_global_constants() -> None:
    """Verify the n-independent constants of Lemma 3.3 (Upgraded Lemma 4.6(2)) once."""
    # (39/40)^{2048} <= e^{-51.2}: 2048 * log(40/39) > 51.2
    assert (Iv.from_int(2048) * IV_LN_40_39).gt(Iv.from_frac(Fraction(512, 10)))
    # C_hi = 21505/10000 > (43/20) / (9999/10000)^2 + 10^-100
    sq_9999 = Iv.from_frac(Fraction(9999, 10000)).sq()
    eps_100 = Iv.from_frac(Fraction(1, 10 ** 100))
    assert (Iv.from_frac(Fraction(43, 20)) / sq_9999 + eps_100).lt(IV_C_HI)
    assert (Iv.from_frac(Fraction(221, 100)) / sq_9999 + eps_100).lt(IV_C_ALL)


def iv_lemma46_layercake(n_iv: Iv, logn_iv: Iv, X_iv: Iv, X_exp_frac: Fraction) -> tuple[Iv, Iv]:
    """
    Exact Iv upper bounds (head_up_iv, rest_L1_up_iv) for Lemma 3.3 + Lemma 3.4,
    valid for n >= 2^80 and 6 <= X <= 2*n^2. All operations strictly in Iv.
    """
    assert n_iv.ge_iv(Iv.pow2(80))
    assert X_iv.ge_iv(Iv.from_int(6))
    assert X_iv.le_iv(Iv.from_int(2) * n_iv.sq())

    # q = ceil(2048 * log n) <= 2048*logn + 1, h <= sqrt(128*n*logn) + 1, N >= (3/2)*n - 1
    q_up = Iv.from_int(2048) * logn_iv + Iv.from_int(1)
    h_up = (Iv.from_int(128) * n_iv * logn_iv).sqrt() + Iv.from_int(1)
    N_lo = Iv.from_frac(Fraction(3, 2)) * n_iv - Iv.from_int(1)
    denom_rn = N_lo - q_up
    assert denom_rn.gt(Iv.from_int(0))
    rn_exp = q_up * (q_up + Iv.from_int(2) * h_up + Iv.from_int(4)) / denom_rn
    assert iv_exp(rn_exp).le_iv(Iv.from_frac(Fraction(10000, 9999)))

    # Tail from O_f: 20000 * n^{-50.2} < 10^{-100}
    n_neg502 = iv_exp(Iv.from_frac(Fraction(-502, 10)) * logn_iv)
    assert (Iv.from_int(20000) * n_neg502).lt(Iv.from_frac(Fraction(1, 10 ** 100)))

    # Layer-cake: E_trunc <= (C_all - 2) + C_all * log(8/C_all) + C_hi * log((X+2)/8)
    # Note log((X+2)/8) = log(X) + log(1 + 2/X) - log(8) <= X_exp*logn + 2/X - log(8) (exact since ln(1+u) <= u)
    # Wait: even better, compute iv_ln((X_iv + 2)/8) or use X_exp*logn + 2/X - log(8) which is strictly tighter AND faster!
    # Check: ln(1 + 2/X) <= 2/X is exact for all X > 0, and 2/X < 10^-20!
    ln_Xp2_8_up = Iv.from_frac(X_exp_frac) * logn_iv + (Iv.from_int(2) / X_iv) - IV_LN_8
    E_trunc_up = (IV_C_ALL - Iv.from_int(2)) + IV_C_ALL * IV_LN_8_CALL + IV_C_HI * ln_Xp2_8_up
    head_up = (Iv.from_int(2) * E_trunc_up + Iv.from_int(2)).sqrt()

    # Rest L^1 bound: 2 * (4 * n^{-16} + (43/20)/(X + 2))
    n_neg16 = iv_pow_int(n_iv, -16)
    rest_L1 = Iv.from_int(2) * (Iv.from_int(4) * n_neg16 + Iv.from_frac(Fraction(43, 20)) / (X_iv + Iv.from_int(2)))
    return head_up.hi_iv(), rest_L1.hi_iv()


def iv_lemma47_step(m_int: int, n_int: int, X_exp_frac: Fraction) -> tuple[Iv, Iv]:
    """
    Exact Iv upper bounds (L2_ret_hi, L1_rest_hi) for one local mixing step (m_int, n_int).
    Zero float, every intermediate quantity strictly wrapped in Iv.
    """
    n_iv = Iv.from_int(n_int)
    logn_iv = iv_ln(n_iv)
    N_up = n_iv * Iv.from_frac(LOG2_3_HI)
    h_up = (Iv.from_int(128) * n_iv * logn_iv).sqrt() + Iv.from_int(1)
    kplus_up = (N_up + Iv.from_int(1)) * Iv(1, -1, 1, -1) + h_up + Iv.from_int(1)
    sd_lo = Iv.from_int(m_int + 2) - kplus_up
    assert sd_lo.gt(Iv.from_int(0)), f"Step ratio too large: m={m_int}, n={n_int}"

    # Fourier bound: Lambda <= (DF_b / sd_lo)^{17/10} = exp(17/10 * (ln(DF_b) - ln(sd_lo)))
    Lam_up = iv_exp(IV_A_B * (IV_LN_DF_B - iv_ln(sd_lo)))

    # Exact Gaussian bound: sum sqrt(p_d) <= (sqrt(2*pi*N_up) + sqrt(2))^{1/2}
    sum_pd_up = ((Iv.from_int(2) * PI_IV * N_up).sqrt() + Iv.from_int(2).sqrt()).sqrt()

    # Cutoff X = n^{X_exp}
    X_iv = iv_exp(Iv.from_frac(X_exp_frac) * logn_iv)
    head_up, rest_up = iv_lemma46_layercake(n_iv, logn_iv, X_iv, X_exp_frac)

    ret_up = (Lam_up * sum_pd_up * head_up).hi_iv()
    return ret_up, rest_up.hi_iv()


def iv_pythagorean_chain(m_int: int, Q_int: int, ratios_list: list[Fraction], X_exp_frac: Fraction) -> tuple[Iv, Iv]:
    """Exact Iv Pythagorean L^2 chain from m_int to Q_int along explicit integer knots."""
    knots = [m_int]
    for r_f in ratios_list:
        nxt = (m_int * r_f.numerator) // r_f.denominator
        if nxt > knots[-1] and nxt < Q_int:
            knots.append(nxt)
    knots.append(Q_int)
    s2 = Iv.from_int(0)
    rL1 = Iv.from_int(0)
    for i in range(len(knots) - 1):
        ret_u, rest_u = iv_lemma47_step(knots[i], knots[i + 1], X_exp_frac)
        s2 = s2 + ret_u.sq()
        rL1 = rL1 + rest_u
    return s2.sqrt().hi_iv(), rL1.hi_iv()


def iv_fixed_len_deficit(delta_int: int, Delta_int: int) -> Iv:
    """
    Exact Iv upper bound on P(|deg_delta(W) - 2*delta| > Delta)
    via Lemma 15.4(2) with exact tilt theta = (Delta+1) / (2*delta + Delta + 1).
    """
    d_iv = Iv.from_int(delta_int)
    x_iv = Iv.from_int(Delta_int + 1)
    th = x_iv / (Iv.from_int(2) * d_iv + x_iv)
    assert th.gt(Iv.from_int(0)) and th.lt(Iv.from_int(1))
    one = Iv.from_int(1)
    log_ub = -(x_iv * iv_ln(one + th) + d_iv * iv_ln(one - th.sq()))
    return (Iv.from_int(2) * iv_exp(log_ub)).hi_iv()


# =============================================================================
# SECTION 4: COMPLETE AUDITED VERIFICATION OF TRACKS B (86), A (87), 0 (94)
# =============================================================================

# Optimal 14-step Pythagorean knots (exact Fractions)
KNOT_RATIOS_14 = [
    Fraction(10542, 10000),
    Fraction(11114, 10000),
    Fraction(11718, 10000),
    Fraction(12355, 10000),
    Fraction(13029, 10000),
    Fraction(13741, 10000),
    Fraction(14494, 10000),
    Fraction(15291, 10000),
    Fraction(16136, 10000),
    Fraction(17031, 10000),
    Fraction(17980, 10000),
    Fraction(18989, 10000),
    Fraction(20062, 10000),
]

# Precompute the track-independent closed-form 15-knot Phase 3 mixing constant C_ret_closed (Fix 6)
def compute_phase3_closed_ret_constant() -> Iv:
    """
    Fix 6 (W2_audit_A6.md): Zero-fudge-factor closed-form 15-knot Pythagorean L^2
    constant valid for ALL delta >= d_min = 2^105 and Q <= 2.02 * delta in Phase 3.
    """
    d_min = Iv.pow2(105)
    log_dmin = iv_ln(d_min)
    # Check h(n)/n + 3/n < 10^{-12} for all n >= 2^105 (monotonically decreasing for n >= e)
    assert (((Iv.from_int(128) * d_min * log_dmin).sqrt() + Iv.from_int(3)) / d_min).lt(Iv.from_frac(Fraction(1, 10 ** 12)))
    # Check (3/2 + sqrt(128*d_min*log(d_min)) + 1) / d_min < 10^{-11}
    assert ((Iv.from_frac(Fraction(5, 2)) + (Iv.from_int(128) * d_min * log_dmin).sqrt()) / d_min).lt(Iv.from_frac(Fraction(1, 10 ** 11)))
    # Check sqrt(2 / d_min) < 10^{-12}
    assert (Iv.from_int(2) / d_min).sqrt().lt(Iv.from_frac(Fraction(1, 10 ** 12)))
    # Check 2.02 * d_min + 2 <= 2.03 * d_min
    assert (Iv.from_frac(Fraction(202, 100)) * d_min + Iv.from_int(2)).le_iv(Iv.from_frac(Fraction(203, 100)) * d_min)

    # Check head_sq <= 4.36 * log(delta) for X = n_i <= 2.02 * delta, delta >= 2^105
    const_head = Iv.from_int(2) * ((IV_C_ALL - Iv.from_int(2)) + IV_C_ALL * IV_LN_8_CALL + IV_C_HI * IV_LN_203_8) + Iv.from_int(2)
    # const_head is positive (~3.1), so const_head / log(delta) <= const_head / log(d_min)
    assert const_head.gt(Iv.from_int(0))
    assert (const_head / log_dmin).lt(Iv.from_frac(Fraction(5, 100)))
    assert (Iv.from_int(2) * IV_C_HI + Iv.from_frac(Fraction(5, 100))).le_iv(Iv.from_frac(Fraction(436, 100)))

    # Verify exact closed-form Chernoff deficit bound def_s <= 2 * d^{-0.85} for ALL d >= 2^105:
    # With x = Delta_s + 1 > sqrt(3.417*d*log d) and t_0 = x/(2d):
    #   x <= sqrt(3.417*d*log d) + 2 => t_0 <= (sqrt(3.417*log(d_min)/d_min) + 2/d_min)/2 < 10^{-13}
    t0_max = ((Iv.from_frac(Fraction(3417, 1000)) * log_dmin / d_min).sqrt() + Iv.from_int(2) / d_min) * Iv(1, -1, 1, -1)
    assert t0_max.lt(Iv.from_frac(Fraction(1, 10 ** 13)))
    # Then -(x^2/(4d)) * (1 - t0_max - t0_max^2) <= -1.005 * 0.85 * (1 - 10^{-12}) * log(d) < -0.85 * log(d)!
    assert (Iv.from_frac(Fraction(1005, 1000)) * (Iv.from_int(1) - t0_max - t0_max.sq())).gt(Iv.from_int(1))
    # Verify M_rest <= 65 / d and 65 * d^{-0.15} < 0.01 => M_rest + def_s <= 2.01 * d^{-0.85}
    assert (Iv.from_int(30) * (Iv.from_int(4) * iv_pow_int(d_min, -15) + Iv.from_frac(Fraction(43, 20)))).lt(Iv.from_int(65))
    assert (Iv.from_int(65) * iv_pow_frac(d_min, Fraction(-15, 100))).lt(Iv.from_frac(Fraction(1, 100)))
    # Verify ceiling slack in Delta_s = ceil(sqrt(3.417 * d * log d)) <= (1 + 10^{-14}) * sqrt(3.417 * d * log d)
    assert (Iv.from_int(1) / (Iv.from_frac(Fraction(3417, 1000)) * d_min * log_dmin).sqrt()).lt(Iv.from_frac(Fraction(1, 10 ** 14)))

    ratios_p3 = [Fraction(1, 1)] + [Fraction(100 + 7 * i, 100) for i in range(1, 15)] + [Fraction(202, 100)]
    assert len(ratios_p3) == 16  # 15 steps
    s2_closed = Iv.from_int(0)
    iv_log2_3 = Iv.from_frac(LOG2_3_HI)
    iv_half_log2_3_pad = Iv.from_frac(LOG2_3_HI / 2) + Iv.from_frac(Fraction(1, 10 ** 11))
    iv_sqrt_436 = Iv.from_frac(Fraction(436, 100)).sqrt()
    iv_1e12 = Iv.from_frac(Fraction(1, 10 ** 12))
    for i in range(len(ratios_p3) - 1):
        r0 = Iv.from_frac(ratios_p3[i])
        r1 = Iv.from_frac(ratios_p3[i + 1])
        c_sd = r0 - iv_half_log2_3_pad * r1
        assert c_sd.gt(Iv.from_int(0))
        c_lam = iv_exp(IV_A_B * (IV_LN_DF_B - iv_ln(c_sd)))
        c_pd = ((Iv.from_int(2) * PI_IV * iv_log2_3 * r1).sqrt() + iv_1e12).sqrt()
        c_step = c_lam * c_pd * iv_sqrt_436
        s2_closed = s2_closed + c_step.sq()
    return s2_closed.sqrt().hi_iv()


def verify_section_8_exact_fractions() -> dict:
    """
    Fix 5 (W2_audit_A6.md): Exact Fraction verification of repaired Lemma 8.3,
    Proposition 8.4 (both 3.4881 accelerated and 10.46 ordinary), Lemma 8.2(1),
    and Census X > 3^{k_j} = 3^{delta_j} for all j >= Jc.
    """
    # Lemma 8.2(1): y >= 4^{delta_i} * 2^{-8*delta_i/5} = 2^{2*delta_i/5} >= 2^{2*16544/5} > 4096
    assert (2 * 16544) // 5 > 12  # 6617 > 12 => 2^6617 > 2^12 = 4096

    # Repaired Lemma 8.3:
    # From repaired Lemma 8.1(2): delta_j <= (1/100 + 2^{-480}) * D_j + j,
    # Delta_S + 3 <= 2^{-250} * D_j, j + 1 <= 2^{-500} * D_j.
    # r_{delta_j} + Delta_S + 3 <= (3/1000 + a6_83_extra) * D_j
    lau_83_extra = Fraction(26, 10 * (1 << 22))
    a6_83_extra = Fraction(3, 10 * (1 << 480)) + Fraction(1, 1 << 250) + Fraction(3, 10 * (1 << 500))
    assert a6_83_extra < lau_83_extra
    c_src = Fraction(28559, 100000)
    # Using (8.1): log(4/3) > 287682/10^6, log(2) < 347/500 (verified in self_test_iv_engine!)
    lhs_83 = Fraction(287682, 10 ** 6) - Fraction(347, 500) * (Fraction(3, 1000) + a6_83_extra)
    assert lhs_83 > c_src

    # Repaired Prop. 8.4 eq. (8.2):
    # Delta_S * log 2 < 2^{-250} * (7/10) * D_j < (287682/10^6) / 9000 * D_j < (log(4/3)/9000) * D_j
    assert Fraction(7, 10 * (1 << 250)) < Fraction(287682, 10 ** 6) / 9000
    # (j + delta_j/8) * log 2 <= (1/800 + 2^{-483} + (9/8)*2^{-500}) * (7/10) * D_j < (219/250000) * D_j
    assert (Fraction(1, 800) + Fraction(1, 1 << 483) + Fraction(9, 8 * (1 << 500))) * Fraction(7, 10) < Fraction(219, 250000)

    # Exact Lau eq. (8.3) rational residual for accelerated step bound c_acc = 34881/10000:
    c_acc = Fraction(34881, 10000)
    res_83 = (
        (c_src * c_acc - Fraction(1, 9000)) * Fraction(287682, 10 ** 6)
        - c_src * c_acc / 12288
        - c_src
        - Fraction(219, 250000)
    )
    assert res_83 == Fraction(25365007801, 192000000000000000)
    assert res_83 > 0

    # Exact Lau eq. (8.4) ordinary step bound 523/50 = 10.46:
    # Need c_acc * (log 2 + c_step) + 1 <= (523/50) * log 2
    # Since 3^200 < 2^317 => log 3 < (317/200)*log 2 => log 2 + c_step < (517/200)*log 2 + 1/12288
    # Using log 2 > 693147/10^6 (verified in self_test_iv_engine!):
    c_ord = Fraction(523, 50)
    res_84 = (c_ord - c_acc * Fraction(517, 200)) * Fraction(693147, 10 ** 6) - c_acc / 12288 - 1
    assert res_84 > 0
    # Also verify eq. (8.4) directly in Iv with c_step = log(3) + 1/12288
    c_step_iv = iv_ln(Iv.from_int(3)) + Iv.from_frac(Fraction(1, 12288))
    assert (Iv.from_frac(c_acc) * (LN2_IV + c_step_iv) + Iv.from_int(1)).lt(Iv.from_frac(c_ord) * LN2_IV)

    # Census (Prop. 6.12): X > (1/4) * (4/3)^delta * 4^delta * 2^{-r_delta} >= (1/4)*(16/(3*2^{3/10}))^delta > 3^delta
    # For delta >= 10: (16 / (3 * 2^{3/10}))^10 / 4 > 3^10 <=> 2^40 / (3^10 * 2^3 * 4) > 3^10 <=> 2^35 > 3^20!
    assert (1 << 35) > 3 ** 20
    # And for every step delta -> delta + 1, 16 / (3 * 2^{3/10}) > 3 <=> 2^40 > 9^10 * 2^3 <=> 2^37 > 3^20!
    assert (1 << 37) > 3 ** 20

    return {
        "lemma_8_2_1_min_intermediate_log2": (2 * 16544) // 5,
        "lemma_8_3_c_src": "28559/100000",
        "prop_8_4_acc_residual": f"{res_83.numerator}/{res_83.denominator}",
        "prop_8_4_acc_step_bound": "34881/10000",
        "prop_8_4_ord_step_bound": "523/50",
        "census_exact_integer_check": "2^35 > 3^20",
    }


def verify_full_track(
    track_key: str,
    E_target: int,
    D0_int: int,
    alpha0_frac: Fraction,
    g_prop_frac: Fraction,
    M0_exact_frac: Fraction,
    win_y_star: int,
    win_interval_str: str,
    win_width_frac: Fraction,
    c_def0_frac: Fraction,
    c_def_frac: Fraction,
    X_exp_frac: Fraction,
    d0_init_frac: Fraction,
    R_prop_steps: int,
    def0_ub: Iv,
    C_ret_closed: Iv,
) -> dict:
    M8 = 3 ** 8

    # -------------------------------------------------------------------------
    # 1. Pre-propagation schedule (0 <= i < j_0) & FIX 3
    # -------------------------------------------------------------------------
    deltas_pre = [16544]
    while True:
        rem = D0_int - sum(deltas_pre)
        nxt = (deltas_pre[-1] * 11) // 10
        if rem <= nxt:
            if rem >= deltas_pre[-1] // 2:
                deltas_pre.append(rem)
            else:
                last = deltas_pre.pop()
                tot = last + rem
                deltas_pre.append(tot // 2)
                deltas_pre.append(tot - tot // 2)
            break
        deltas_pre.append(nxt)
    j0 = len(deltas_pre)
    assert sum(deltas_pre) == D0_int

    # FIX 3a: Full pre-phase deficit sum over ALL 1 <= i < j0 (NOT truncated at 20!)
    full_pre_def = Iv.from_int(0)
    for i in range(1, j0):
        di = deltas_pre[i]
        full_pre_def = full_pre_def + iv_fixed_len_deficit(di, di // 10)
    assert full_pre_def.lt(Iv.from_frac(Fraction(1, 10 ** 13)))

    # Single-step Lemma 5.3 for 0 <= i < j0 - 1 (exact Fraction)
    # Note: 2*e_i + Di_lim < (2 - LOG2_3_HI)*di - 1 implies e_i + Di_lim < (2 - LOG2_3_HI)*di - 1 (Lemma 16.2 for 10 <= i < j0 - 1)!
    for i in range(j0 - 1):
        di = deltas_pre[i]
        Di_lim = 1600 if i == 0 else (di // 10)
        e_i = max(0, deltas_pre[i + 1] - di)
        assert Fraction(2 * e_i + Di_lim, 1) < (2 - LOG2_3_HI) * di - 1, f"Pre Lemma 5.3 failed at i={i}"

    # Global degree filter at j_0: Delta_tot = ceil(sqrt(4.02 * c_def0 * D0 * log(D0)))
    D0_iv = Iv.from_int(D0_int)
    Delta_tot = (
        Iv.from_frac(Fraction(402, 100) * c_def0_frac) * D0_iv * iv_ln(D0_iv)
    ).sqrt().ceil_hi_int()
    def_glob = iv_fixed_len_deficit(D0_int, Delta_tot)
    assert def_glob.lt(Iv.from_frac(Fraction(1, 10 ** 9)))

    # Phase 2 start block length & period d_0
    delta_j0 = (D0_int * alpha0_frac.numerator) // alpha0_frac.denominator
    d0 = D0_int + delta_j0

    # FIX 3b: Direct global boundary bounds at i = j_0 (do NOT invoke single-step Lemma 5.3/16.2 at i = j_0 - 1!)
    # 1) Direct global Lemma 5.3: s_{w_<j0} >= 4^{delta_{j0}} since log2(s_{w_<j0}) > (2 - LOG2_3_HI)*D0 - Delta_tot > 2*delta_j0
    assert (2 - LOG2_3_HI) * D0_int - Delta_tot > 2 * delta_j0
    # 2) Direct global Lemma 16.2 tail at j0: wt(w_<j0) * 2^{delta_{j0} + 1} < 2^{-10000}
    assert Delta_tot - (2 - LOG2_3_HI) * D0_int + delta_j0 + 1 < -10000

    # Exact Fraction selector offset tail checks (i = 0..9, zero float!)
    assert Fraction(1600, 1) - (2 - LOG2_3_HI) * 16544 + 600 < -4600
    D10 = sum(deltas_pre[:10])
    Delta10_sum = 1600 + sum(d // 10 for d in deltas_pre[1:10])
    assert Fraction(Delta10_sum, 1) - (2 - LOG2_3_HI) * D10 + deltas_pre[10] + 1 < -10000
    # Combined tail: 9*2^-4600 + 2^-10000 (from v_10..v_{j0-1}) + 2^-10000 (from v_{j0}..) < 2^-4000
    assert Fraction(9, 1 << 4600) + Fraction(2, 1 << 10000) < Fraction(1, 1 << 4000)

    # Selector probability loss for off(v_i) <= 2^600 (1 <= i <= 9): <= 9 * (43/20) / (2^600 + 2)
    sel_prob_loss = Iv.from_frac(Fraction(9 * 43, 20 * ((1 << 600) + 2)))
    assert (full_pre_def + sel_prob_loss).lt(Iv.from_int(1))
    M0_iv_exact = Iv.from_frac(M0_exact_frac)
    loss_M0 = (Iv.from_int(M8) * (def0_ub + def_glob) + M0_iv_exact * (full_pre_def + sel_prob_loss)).hi_iv()
    assert loss_M0.lt(Iv.from_frac(Fraction(1, 10 ** 4)))
    M0_eff_lo = (M0_iv_exact - loss_M0).lo_iv()
    assert M0_eff_lo.gt(Iv.from_int(0))

    # Headline exact integer check: 4 + (317/200) * d0 < 2^{E_target} (and tight > 2^{E_target - 1})
    assert 4 * 200 + 317 * d0 < 200 * (1 << E_target)
    assert 4 * 200 + 317 * d0 > 200 * (1 << (E_target - 1))

    # -------------------------------------------------------------------------
    # 2. Phase 2 propagation (r = 0 .. R_prop_steps - 1) in exact Iv & Fraction
    # -------------------------------------------------------------------------
    deltas_prop = [delta_j0]
    for _ in range(R_prop_steps + 1):
        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)

    D_cur = D0_int
    Delta_S = Delta_tot
    alphas: list[Iv] = []
    betas: list[Iv] = []
    w_half_iv = Iv.from_frac(win_width_frac / 2) + Iv.pow2(-999)
    c_402_def = Iv.from_frac(Fraction(402, 100) * c_def_frac)

    for r in range(R_prop_steps):
        d_r = deltas_prop[r]
        d_next = deltas_prop[r + 1]
        Q_r = d_r + d_next

        # Exact Fraction Lemma 16.3: 3^{Q_r} * wt(w) < 2^{-1000}
        assert Q_r * LOG2_3_HI + Delta_S - (2 - LOG2_3_HI) * D_cur < -1000

        # Exact integer Delta_r = ceil(sqrt(4.02 * c_def * d_r * log(d_r)))
        d_iv = Iv.from_int(d_r)
        Delta_r = (c_402_def * d_iv * iv_ln(d_iv)).sqrt().ceil_hi_int()

        # Exact Fraction Lemma 5.3 (and Lemma 16.2): 4^{d_next - d_r} * wt(v_r) < 1/2
        assert Fraction(2 * (d_next - d_r) + Delta_r, 1) < (2 - LOG2_3_HI) * d_r - 1

        H_r_up = (w_half_iv * Iv.from_int(2 * Delta_S + 1)).hi_iv()
        M_ret_up, M_rest_up = iv_pythagorean_chain(d_r, Q_r, KNOT_RATIOS_14, X_exp_frac)
        def_r_up = iv_fixed_len_deficit(d_r, Delta_r)

        alpha_r = (H_r_up.sqrt() * M_ret_up).hi_iv()
        beta_r = (H_r_up * (M_rest_up + def_r_up)).hi_iv()
        alphas.append(alpha_r)
        betas.append(beta_r)

        D_cur += d_r
        Delta_S += Delta_r

    # -------------------------------------------------------------------------
    # 3. Exact discrete ODE through Phase 2 (r = 0 .. R_prop_steps - 1)
    # -------------------------------------------------------------------------
    a0 = alphas[0]
    b0 = betas[0]
    d0_init_iv = Iv.from_frac(d0_init_frac)
    lin_w = a0.sq() / (Iv.from_int(4) * d0_init_iv.sq())
    one = Iv.from_int(1)

    # Jensen monotonicity: (1 - lin_w) - a0 / (2 * sqrt(M0_eff_lo)) > 0
    deriv_M0 = (one - lin_w) - a0 / (Iv.from_int(2) * M0_eff_lo.sqrt())
    assert deriv_M0.gt(Iv.from_int(0))
    avail = (one - lin_w) * M0_eff_lo - a0 * M0_eff_lo.sqrt() - b0
    assert avail.gt(Iv.from_int(0))
    assert b0.le_iv(d0_init_iv.sq())

    c_cur = avail.lo_iv().sqrt().lo_iv()
    d_prev = d0_init_iv.hi_iv()

    for r in range(1, R_prop_steps):
        ar = alphas[r]
        br = betas[r]
        rhs = ar * (c_cur + d_prev) + br
        disc = c_cur.sq() - rhs
        assert disc.gt(Iv.from_int(0)), f"ODE failed at r={r}"
        dr_iv = c_cur - disc.sqrt()
        # Verify 2 * dr >= ar (required for monotonicity in u_r >= c_r!)
        assert (Iv.from_int(2) * dr_iv).ge_iv(ar)
        dr_up = dr_iv.hi_iv()
        c_cur = (c_cur - dr_up).lo_iv()
        d_prev = dr_up
        assert c_cur.gt(Iv.from_frac(Fraction(5, 1000)))

    # -------------------------------------------------------------------------
    # 4. FIX 6: 100% Rigorous Closed-Form 15-Knot Phase 3 Tail & ODE Tail Induction
    # -------------------------------------------------------------------------
    J1 = j0 + R_prop_steps
    d_J1 = deltas_prop[R_prop_steps]
    D_J1 = D_cur
    Delta_S_J1 = Delta_S
    assert d_J1 >= (1 << 105)

    d_J1_iv = Iv.from_int(d_J1)
    log_dJ1 = iv_ln(d_J1_iv)
    # Compute exact track multiplier M_Delta so Delta_S(J1 + s) <= M_Delta * sqrt(3.417 * delta_{J1+s} * log(delta_{J1+s})) for ALL s >= 0!
    # Convex combination lemma: with r = sqrt(100/101), (1 + 10^-14) * r / (1 - r) < 201 < 202.
    r_sqrt_g = Iv.from_frac(Fraction(100, 101)).sqrt()
    geom_p3_cap = ((Iv.from_int(1) + Iv.from_frac(Fraction(1, 10 ** 14))) * r_sqrt_g / (one - r_sqrt_g)).ceil_hi_int()
    assert geom_p3_cap <= 202
    base_sqrt_J1 = (Iv.from_frac(Fraction(3417, 1000)) * d_J1_iv * log_dJ1).sqrt()
    C_J1_mult = (Iv.from_int(Delta_S_J1) / base_sqrt_J1).ceil_hi_int()
    M_Delta = max(C_J1_mult, geom_p3_cap)

    # H_{J1+s} <= H_coef * delta_s^{1/2} * (log delta_s)^{1/2} for ALL s >= 0
    # Note: 2 * Delta_S + 1 <= (2 * M_Delta * sqrt(3.417) + 10^-10) * sqrt(delta_s * log delta_s)
    assert (Iv.from_int(1) / (d_J1_iv * log_dJ1).sqrt()).lt(Iv.from_frac(Fraction(1, 10 ** 10)))
    H_coef = (w_half_iv * (Iv.from_int(2 * M_Delta) * Iv.from_frac(Fraction(3417, 1000)).sqrt() + Iv.from_frac(Fraction(1, 10 ** 10)))).hi_iv()

    # Exact closed-form geometric ratios (ZERO fudge factors!):
    # delta_{J1+s} in [d_J1 * (101/100)^s, d_J1 * (101001/100000)^s]
    # log(delta_{J1+s}) <= log(d_J1) * (1 + s * u) <= log(d_J1) * exp(s * u), u = log(101001/100000)/log(d_J1)
    u_log_step = IV_LN_101001_100000 / log_dJ1
    r_alpha = (iv_exp(Iv.from_frac(Fraction(-120, 100)) * IV_LN_101_100 + Iv.from_frac(Fraction(3, 4)) * u_log_step)).hi_iv()
    r_beta = (iv_exp(Iv.from_frac(Fraction(-35, 100)) * IV_LN_101_100 + Iv.from_frac(Fraction(1, 2)) * u_log_step)).hi_iv()
    assert r_alpha.lt(Iv.from_frac(Fraction(9885, 10000)))
    assert r_beta.lt(Iv.from_frac(Fraction(9967, 10000)))

    C_alpha_closed = (H_coef.sqrt() * C_ret_closed).hi_iv()
    C_beta_closed = (H_coef * Iv.from_frac(Fraction(201, 100))).hi_iv()

    A0_tail = (C_alpha_closed * iv_pow_frac(d_J1_iv, Fraction(-120, 100)) * iv_pow_frac(log_dJ1, Fraction(3, 4))).hi_iv()
    B0_tail = (C_beta_closed * iv_pow_frac(d_J1_iv, Fraction(-35, 100)) * log_dJ1.sqrt()).hi_iv()
    alpha_tail_sum = (A0_tail / (one - r_alpha)).hi_iv()
    beta_tail_sum = (B0_tail / (one - r_beta)).hi_iv()
    assert alpha_tail_sum.lt(Iv.from_frac(Fraction(1, 10 ** 5)))
    assert beta_tail_sum.lt(Iv.from_frac(Fraction(1, 10 ** 4)))

    # Explicit ODE tail induction side-condition checks (for ALL s >= 0!)
    d_max = Iv.from_frac(Fraction(1, 10 ** 5))
    assert d_prev.le_iv(d_max)
    c_half = (c_cur * Iv(1, -1, 1, -1)).lo_iv()
    d_tilde_0 = (Iv.from_frac(Fraction(11, 10)) * A0_tail + B0_tail / c_half).hi_iv()
    assert d_tilde_0.le_iv(d_max)
    assert (Iv.from_frac(Fraction(12, 10)) * c_half - d_max - Iv.from_frac(Fraction(11, 10)) * d_tilde_0).gt(Iv.from_int(0))
    assert (one - d_tilde_0 / c_half).gt(Iv.from_int(0))

    c_final = (c_cur - Iv.from_frac(Fraction(11, 10)) * alpha_tail_sum - beta_tail_sum / c_half).lo_iv()
    assert c_final.ge_iv(c_half)
    Z_final_lo = c_final.sq().lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-20))
    assert Z_final_lo.gt(Iv.pow2(-28))

    # -------------------------------------------------------------------------
    # 5. FIX 4 & FIX 5: Exact Phase 3 Recurrence to Jc = J1 + 45000 & Downstream Checks
    # -------------------------------------------------------------------------
    P3_STEPS = 45000
    Jc = J1 + P3_STEPS
    d_cur = d_J1
    D_sum = D_J1
    Delta_S_hi = Delta_S_J1

    # Pure integer upper bound on Delta_j = ceil(sqrt(3.417 * d_cur * log(d_cur))) at every step!
    # Since d_cur < 2^{bl} and ln(2) < 693147181 / 10^9 (verified in self_test_iv_engine!):
    # 3.417 * d_cur * log(d_cur) < (3417 * 693147181 * bl * d_cur) / 10^{12}
    # => Delta_j <= isqrt((3417 * 693147181 * bl * d_cur) // 10^{12} + 1) + 1!
    LN2_NUM = 693147181
    COEF_NUM = 3417 * LN2_NUM
    COEF_DEN = 10 ** 12

    # Also verify Phase 3 Lemma 16.3 (3^{Q_j} * wt(w) < 2^{-1000}) at EVERY step s = 0..45000!
    # Cross-multiplied exact integer check:
    # Q_j * 24727 + 15601 * Delta_S_hi - (2 * 15601 - 24727) * D_sum < -1000 * 15601
    C_2M = 2 * 15601 - 24727  # 6475
    C_M1000 = -1000 * 15601

    for _ in range(P3_STEPS):
        d_next = d_cur + (d_cur + 99) // 100
        Q_j = d_cur + d_next
        assert Q_j * 24727 + 15601 * Delta_S_hi - C_2M * D_sum < C_M1000
        bl = d_cur.bit_length()
        Delta_j_hi = math.isqrt((COEF_NUM * bl * d_cur) // COEF_DEN + 1) + 1
        D_sum += d_cur
        Delta_S_hi += Delta_j_hi
        d_cur = d_next

    # At j = Jc:
    d_Jc = d_cur
    D_Jc = D_sum
    d_Jc_iv = Iv.from_int(d_Jc)
    log_dJc = iv_ln(d_Jc_iv)
    log2_dJc = iv_log2(d_Jc_iv)

    # Check closed-form Delta_S upper bound at Jc (valid for ALL j >= Jc):
    Delta_S_closed_Jc = (Iv.from_int(M_Delta) * (Iv.from_frac(Fraction(3417, 1000)) * d_Jc_iv * log_dJc).sqrt()).ceil_hi_int()
    assert Delta_S_hi * 100 <= Delta_S_closed_Jc * 102
    Delta_S_Jc_ub = max(Delta_S_hi, Delta_S_closed_Jc)
    Delta_Jc_exact = (c_402_def * d_Jc_iv * log_dJc).sqrt().ceil_hi_int()

    # FIX 4: FULL Proposition 6.11 bound INCLUDING CAP TERM at j = Jc AND decay for ALL j >= Jc!
    # Using closed-form Delta_S(j) <= M_Delta * sqrt(3.417 * delta_j * log(delta_j)) so monotonicity holds for ALL j >= Jc!
    R_Jc = 29 + (Jc // 56)
    Delta_S_p611 = Iv.from_int(Delta_S_closed_Jc)
    H_Jc = (w_half_iv * (Iv.from_int(2) * Delta_S_p611 + one)).hi_iv()
    shifts_Jc = (Iv.from_int(2) * Delta_S_p611 + Iv.from_int(2)).hi_iv()
    pref_Jc = (H_Jc * shifts_Jc).hi_iv()

    # Term 1: 2 * Mo(delta_Jc) <= 2 * 2^365 * delta_Jc^{-18693/10000} * log(delta_Jc) (Lau eq. (4.5))
    Mo_term = (pref_Jc * Iv.pow2(366) * iv_pow_frac(d_Jc_iv, -a_O) * log_dJc).hi_iv()
    # Term 2: (2^116 + 2^113) * delta_Jc^{-6} (Lau Prop. 6.11)
    deg6_term = (pref_Jc * Iv.from_int((1 << 116) + (1 << 113)) * iv_pow_int(d_Jc_iv, -6)).hi_iv()
    # Term 3 (FIX 4 — THE CAP TERM!): 2^{-(R_Jc + 1)}
    cap_term = (pref_Jc * Iv.pow2(-(R_Jc + 1))).hi_iv()
    T_Jc_total = (Mo_term + deg6_term + cap_term).hi_iv()
    assert T_Jc_total.lt(Iv.pow2(-29)), f"Prop 6.11 FAILED at Jc={Jc}"

    # Verify ALL 3 terms of closed-form T_j STRICTLY DECREASE for ALL j >= Jc:
    # Factor of pref_j = H_j * shifts_j per step j -> j+1 is <= (101001/100000) * (1 + ln(1.01001)/ln(d_Jc))
    # Cap term multiplies by 2^{-1/56} per step (or on average; wait: R_j = 29 + floor(j/56) steps by 1 every 56 steps,
    # while R_j + 1 > 29 + j/56 is Lau's exact bound `2^{-29 - j/56}`, so using 2^{-(29 + j/56)} gives smooth per-step factor 2^{-1/56}!)
    # Let's verify using Lau's smooth bound R_j + 1 >= 29 + j/56 (so cap_term_smooth = pref_Jc * 2^{-29 - Jc/56} >= cap_term * 2^{-1} ->
    # wait: R_j = 29 + floor(j/56) > 29 + j/56 - 1 => R_j + 1 > 29 + j/56 => 2^{-(R_j+1)} < 2^{-29 - j/56}!)
    cap_term_smooth = (pref_Jc * iv_pow_frac(Iv.from_int(2), Fraction(-29 * 56 - Jc, 56))).hi_iv()
    T_Jc_smooth = (Mo_term + deg6_term + cap_term_smooth).hi_iv()
    assert T_Jc_smooth.lt(Iv.pow2(-29)), f"Smooth Prop 6.11 FAILED at Jc={Jc}"
    log_step_Jc = one + IV_LN_101001_100000 / log_dJc
    cap_step_ratio = Iv.from_frac(Fraction(101001, 100000)) * log_step_Jc * iv_pow_frac(Iv.from_int(2), Fraction(-1, 56))
    assert cap_step_ratio.lt(Iv.from_frac(Fraction(998, 1000)))
    Mo_step_ratio = (
        Iv.from_frac(Fraction(101001, 100000))
        * iv_pow_frac(Iv.from_frac(Fraction(101, 100)), -a_O)
        * log_step_Jc.sq()
    )
    assert Mo_step_ratio.lt(Iv.from_frac(Fraction(995, 1000)))
    deg6_step_ratio = (
        Iv.from_frac(Fraction(101001, 100000))
        * iv_pow_int(Iv.from_frac(Fraction(101, 100)), -6)
        * log_step_Jc
    )
    assert deg6_step_ratio.lt(Iv.from_frac(Fraction(96, 100)))

    # Prop. 6.11 Lemma 16.3 condition at Q = 2.6 * delta_j for all j >= Jc:
    Q_611 = (13 * d_Jc) // 5 + 1
    assert Q_611 * LOG2_3_HI + Delta_S_Jc_ub - (2 - LOG2_3_HI) * D_Jc < -1000
    # And for ALL j >= Jc: d_j <= (1/100 + 2^-480 + 2^-500)*D_j < (1/100 + 2^-400)*D_j
    assert Fraction(1, 1 << 480) + Fraction(1, 1 << 500) < Fraction(1, 1 << 400)
    assert D_Jc > 10000
    assert Fraction(13, 5) * (Fraction(1, 100) + Fraction(1, 1 << 400)) * LOG2_3_HI + Fraction(1, 1 << 250) < (2 - LOG2_3_HI) - Fraction(1, 3)

    # FIX 5: Repaired Lemma 8.1(2) & all Section 8 scale bounds at Jc (and inductively for ALL j >= Jc!)
    # Recall E_j = delta_j - D_j/100 - j is STRICTLY DECREASING for j >= J1 (since ceil(d/100) - d/100 - 1 <= -1/100 < 0),
    # while D_j strictly increases! So checking E_Jc <= D_Jc / 2^480 proves delta_j <= (1/100 + 2^{-480})*D_j + j for ALL j >= Jc!
    E_Jc = Fraction(d_Jc, 1) - Fraction(D_Jc, 100) - Fraction(Jc, 1)
    assert E_Jc <= Fraction(D_Jc, 1 << 480)
    assert Fraction(Delta_S_Jc_ub + 3, 1) <= Fraction(D_Jc, 1 << 250)
    assert Fraction(Jc + 1, 1) <= Fraction(D_Jc, 1 << 500)
    # Also verify D_j / (j+1) is strictly increasing for j >= Jc: d_Jc / D_Jc > 1/101 > 1/(Jc+1)
    assert Fraction(d_Jc, D_Jc) > Fraction(1, 101) > Fraction(1, Jc + 1)

    # Lemma 6.8 reachability overlap for ALL j >= Jc:
    # (Delta_j + 2 * Delta_S(j) + 10) / delta_j <= (1 + 2*M_Delta)*sqrt(3.417*log(d_Jc)/d_Jc) + 12/d_Jc < 37/1000
    ratio_68_closed = (
        Iv.from_int(1 + 2 * M_Delta) * (Iv.from_frac(Fraction(3417, 1000)) * log_dJc / d_Jc_iv).sqrt()
        + Iv.from_int(12) / d_Jc_iv
    ).hi_iv()
    assert ratio_68_closed.lt(Iv.from_frac(Fraction(37, 1000)))
    assert Fraction(Delta_Jc_exact + 2 * Delta_S_Jc_ub + 10, d_Jc) < Fraction(37, 1000)

    # Proposition 7.4: B_Jc = D_Jc + Delta_S_Jc_ub + d_Jc < 2^{d0} < 3^{d0}
    B_Jc = D_Jc + Delta_S_Jc_ub + d_Jc
    assert B_Jc.bit_length() < d0
    assert d0 >= 352

    # Summary numbers (exact Iv / Fraction formatting — zero float!)
    sum_alpha = Iv.from_int(0)
    for a in alphas:
        sum_alpha = sum_alpha + a
    sum_beta = Iv.from_int(0)
    for b in betas:
        sum_beta = sum_beta + b
    log2_d0_iv = iv_log2(Iv.from_int(d0))
    log2_317_d0_iv = iv_log2(Iv.from_frac(Fraction(317 * d0, 200)))

    return {
        "track": track_key,
        "E_target": E_target,
        "bits_saved_vs_lau": 163 - E_target,
        "j0": j0,
        "D0": str(D0_int),
        "delta_j0": str(delta_j0),
        "d0": str(d0),
        "log2_d0_enclosure": [fmt_iv_lo(log2_d0_iv, 6), fmt_iv_hi(log2_d0_iv, 6)],
        "log2_317_200_d0_enclosure": [fmt_iv_lo(log2_317_d0_iv, 6), fmt_iv_hi(log2_317_d0_iv, 6)],
        "headline_inequality_verified": True,
        "window": {
            "y_star": win_y_star,
            "interval": win_interval_str,
            "width": f"{win_width_frac.numerator}/{win_width_frac.denominator}",
            "M0_eff_lo_dec": fmt_iv_lo(M0_eff_lo, 8),
        },
        "fix3_prephase": {
            "full_pre_def_sum_ub": fmt_iv_sci_hi(full_pre_def, 5),
            "def_glob_ub": fmt_iv_sci_hi(def_glob, 5),
            "loss_M0_ub": fmt_iv_sci_hi(loss_M0, 5),
            "Delta_tot": str(Delta_tot),
            "direct_s_j0_ge_4_pow_delta_j0": True,
            "direct_16_2_tail_lt_2_neg10000": True,
        },
        "phase2": {
            "R_prop_steps": R_prop_steps,
            "g_prop": f"{g_prop_frac.numerator}/{g_prop_frac.denominator}",
            "alpha_0_ub": fmt_iv_hi(alphas[0], 8),
            "sum_alpha_ub": fmt_iv_hi(sum_alpha, 8),
            "sum_beta_ub": fmt_iv_sci_hi(sum_beta, 5),
            "c_at_J1_lo": fmt_iv_lo(c_cur, 8),
            "d_prev_at_J1_ub": fmt_iv_sci_hi(d_prev, 5),
            "d_J1_bit_length": d_J1.bit_length(),
        },
        "fix6_phase3_tail": {
            "M_Delta": M_Delta,
            "r_alpha_ub": fmt_iv_hi(r_alpha, 8),
            "r_beta_ub": fmt_iv_hi(r_beta, 8),
            "alpha_tail_sum_ub": fmt_iv_sci_hi(alpha_tail_sum, 5),
            "beta_tail_sum_ub": fmt_iv_sci_hi(beta_tail_sum, 5),
            "d_tilde_0_ub": fmt_iv_sci_hi(d_tilde_0, 5),
            "ode_tail_side_conditions_verified": True,
            "c_final_lo": fmt_iv_lo(c_final, 8),
            "Z_final_lo": fmt_iv_sci_lo(Z_final_lo, 5),
            "Z_final_gt_2_neg28": True,
        },
        "fix4_prop_6_11": {
            "J1": J1,
            "Jc": Jc,
            "R_Jc": R_Jc,
            "log2_delta_Jc_lo": fmt_iv_lo(log2_dJc, 4),
            "log2_cap_term_ub": fmt_iv_hi(iv_log2(cap_term), 4),
            "log2_cap_term_smooth_ub": fmt_iv_hi(iv_log2(cap_term_smooth), 4),
            "log2_Mo_term_ub": fmt_iv_hi(iv_log2(Mo_term), 4),
            "log2_deg6_term_ub": fmt_iv_hi(iv_log2(deg6_term), 4),
            "log2_total_T_Jc_smooth_ub": fmt_iv_hi(iv_log2(T_Jc_smooth), 4),
            "cap_step_ratio_ub": fmt_iv_hi(cap_step_ratio, 6),
            "Mo_step_ratio_ub": fmt_iv_hi(Mo_step_ratio, 6),
            "deg6_step_ratio_ub": fmt_iv_hi(deg6_step_ratio, 6),
            "lt_2_neg29_for_all_j_ge_Jc": True,
        },
        "fix5_section_8_and_downstream": {
            "repaired_lemma_8_1_2_all_j_ge_Jc": True,
            "lemma_6_8_ratio_closed_ub": fmt_iv_sci_hi(ratio_68_closed, 4),
            "prop_7_4_B_Jc_bit_length": B_Jc.bit_length(),
            "prop_7_4_verified": True,
        },
    }


# =============================================================================
# SECTION 5: NEGATIVE / OBSTRUCTION RESULTS (M_2(0..4) & L^p' INTERPOLATION)
# =============================================================================

def verify_negative_results() -> dict:
    def exact_rho_mod3n(n: int) -> list[Fraction]:
        if n == 0:
            return [Fraction(1, 1)]
        prev = exact_rho_mod3n(n - 1)
        M = 3 ** n
        Mprev = 3 ** (n - 1)
        L = 3 ** (n - 1)
        geom_denom = (1 << (2 * L)) - 1
        cur = [Fraction(0, 1)] * M
        for y in range(M):
            r = y % 3
            if r == 0:
                continue
            a0 = 1 if r == 2 else 2
            s = Fraction(0, 1)
            for k in range(L):
                a = a0 + 2 * k
                x = (((1 << a) * y - 1) // 3) % Mprev
                s += Fraction(3 << (2 * L - a), geom_denom) * prev[x]
            cur[y] = s
        return cur

    M2_exact = []
    for n in range(5):
        rn = exact_rho_mod3n(n)
        m2 = sum(v * v for v in rn) / (3 ** n)
        M2_exact.append(m2)
    assert M2_exact[0] == Fraction(1, 1)
    assert M2_exact[1] == Fraction(5, 3)
    assert M2_exact[2] == Fraction(15, 7)
    for n in range(1, 5):
        assert M2_exact[n] > M2_exact[n - 1]

    young_exps = {}
    for p_prime in (Fraction(2, 1), Fraction(5, 2), Fraction(3, 1), Fraction(4, 1)):
        exp_val = Fraction(1, 2) - 2 * A_B / p_prime + Fraction(85, 100) * (1 - Fraction(2, 1) / p_prime)
        if p_prime > 2:
            assert exp_val > Fraction(1, 2) - A_B
        young_exps[str(p_prime)] = str(exp_val)

    return {
        "M2_exact": {str(n): str(M2_exact[n]) for n in range(5)},
        "M2_strictly_increasing_0_to_4": True,
        "young_Lp_exponents": young_exps,
        "optimal_p_prime_eq_2": True,
    }


# =============================================================================
# MAIN CERTIFICATE GENERATOR
# =============================================================================

def certificate() -> dict:
    # 0. Self-test dyadic interval engine & Lau baseline
    self_test_iv_engine()
    verify_lemma_4_6_global_constants()

    iv_BF_b = iv_pow_frac(Iv.from_frac(Fraction(15, 2)) * IV_DF_B, A_B)
    iv_log2_BF_b = iv_log2(iv_BF_b)
    assert iv_log2_BF_b.gt(Iv.from_frac(Fraction(881188851176, 10 ** 10)))
    assert iv_log2_BF_b.lt(Iv.from_frac(Fraction(881188851177, 10 ** 10)))

    d0_lau = 5 * (1 << 160)
    assert 4 * 200 + 317 * d0_lau < 200 * (1 << 163)
    assert 4 * 200 + 317 * d0_lau > 200 * (1 << 162)

    # 1. Fix 1: Lemma 3.2 (upgraded Lemma 4.3)
    lemma_3_2_cert = verify_lemma_3_2_fix1()

    # 2. Fix 2: Exact stdlib int64 q = 8 window
    M0_4412_exact, q8_cert = verify_q8_window_fix2()
    M0_lau_exact = Fraction((3 ** 8) * 617014680840434, 1 << 62)

    # 3. Unit checks (Lemma 3.4 brute force, Lemma 3.5, block-0 deficit, Phase 3 closed ret, Sec. 8)
    unit_34_35 = verify_lemma_3_4_and_3_5_unit_checks()
    def0_ub = iv_fixed_len_deficit(16544, 1600)
    assert def0_ub.lt(Iv.from_frac(Fraction(1, 10 ** 15)))
    C_ret_closed = compute_phase3_closed_ret_constant()
    sec8_cert = verify_section_8_exact_fractions()

    # 4. Full end-to-end verification of all three tracks (Track 0, Track A, Track B)
    track_B_cert = verify_full_track(
        track_key="Track B (Full A6 + exact q=8 window y=4412, (19/32, 20/32])",
        E_target=86,
        D0_int=256 * (1 << 77),
        alpha0_frac=Fraction(1222, 10000),
        g_prop_frac=Fraction(28, 25),
        M0_exact_frac=M0_4412_exact,
        win_y_star=4412,
        win_interval_str="(19/32, 20/32]",
        win_width_frac=Fraction(1, 32),
        c_def0_frac=Fraction(4, 10),
        c_def_frac=Fraction(85, 100),
        X_exp_frac=Fraction(85, 100),
        d0_init_frac=Fraction(14, 100),
        R_prop_steps=160,
        def0_ub=def0_ub,
        C_ret_closed=C_ret_closed,
    )

    track_A_cert = verify_full_track(
        track_key="Track A (Full A6 + Lau unmodified Y_8(6275, [0, 3/4]))",
        E_target=87,
        D0_int=384 * (1 << 77),
        alpha0_frac=Fraction(1222, 10000),
        g_prop_frac=Fraction(28, 25),
        M0_exact_frac=M0_lau_exact,
        win_y_star=6275,
        win_interval_str="[0, 3/4]",
        win_width_frac=Fraction(3, 4),
        c_def0_frac=Fraction(4, 10),
        c_def_frac=Fraction(85, 100),
        X_exp_frac=Fraction(85, 100),
        d0_init_frac=Fraction(25, 100),
        R_prop_steps=160,
        def0_ub=def0_ub,
        C_ret_closed=C_ret_closed,
    )

    track_0_cert = verify_full_track(
        track_key="Track 0 (Fixed-Length + L^2 + Layer-Cake, Lau unmodified g=1.01 & Y_8(6275, [0, 3/4]))",
        E_target=94,
        D0_int=315 * (1 << 85),
        alpha0_frac=Fraction(1, 100),
        g_prop_frac=Fraction(101, 100),
        M0_exact_frac=M0_lau_exact,
        win_y_star=6275,
        win_interval_str="[0, 3/4]",
        win_width_frac=Fraction(3, 4),
        c_def0_frac=Fraction(4, 10),
        c_def_frac=Fraction(85, 100),
        X_exp_frac=Fraction(85, 100),
        d0_init_frac=Fraction(12, 100),
        R_prop_steps=1400,
        def0_ub=def0_ub,
        C_ret_closed=C_ret_closed,
    )

    # 5. Negative / obstruction results
    neg_cert = verify_negative_results()

    return {
        "theorem": "A6 L^2 Histogram-Mixing Coupling Theorem (Audited Stdlib-Only Certificate)",
        "source_baseline": {
            "paper": "Kenny Lau, Explicit positive lower density for the Collatz Conjecture (hexagon:2610.00249v2)",
            "fourier_unchanged": True,
            "seed_unchanged_1_step": True,
            "DF_b": DF_B,
            "A_b": "17/10",
            "a_b": "29/20",
            "DF_o": str(DF_O),
            "A_o": "21193/10000",
            "a_o": "18693/10000",
            "log2_BF_b_enclosure": [fmt_iv_lo(iv_log2_BF_b, 10), fmt_iv_hi(iv_log2_BF_b, 10)],
            "d0_lau": "5 * 2^160",
            "E_lau": 163,
        },
        "arithmetic_engine": {
            "stdlib_only": True,
            "imports": ["bisect", "fractions", "json", "math"],
            "third_party_imports": [],
            "float_assertions": 0,
            "dyadic_interval_precision_bits": PREC,
            "self_test_passed": True,
        },
        "audited_fixes_verified": {
            "fix1_lemma_3_2_globally_nonincreasing_U_fix": True,
            "fix2_q8_Y0_hi_explicit_D1_init": True,
            "fix3_full_prephase_deficit_and_direct_j0_boundary": True,
            "fix4_prop_6_11_full_bound_with_cap_term_Jc_J1_plus_45000": True,
            "fix5_repaired_lemma_8_1_2_and_section_8_exact_fraction": True,
            "fix6_rigorous_15knot_phase3_tail_and_ode_tail_induction": True,
        },
        "lemma_3_2_offset_tail": lemma_3_2_cert,
        "q8_joint_law_window": q8_cert,
        "lemma_3_4_and_3_5_unit_checks": unit_34_35,
        "block0_deficit_ub": fmt_iv_sci_hi(def0_ub, 5),
        "phase3_closed_15knot_C_ret_ub": fmt_iv_sci_hi(C_ret_closed, 6),
        "section_8_exact_fractions": sec8_cert,
        "tracks": {
            "track_0": track_0_cert,
            "track_A": track_A_cert,
            "track_B": track_B_cert,
        },
        "negative_results": neg_cert,
        "all_verified": True,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
