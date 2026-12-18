#!/usr/bin/env python3
"""
W2_stdlib_comp1.py — 100% Python 3.10+ Stdlib-Only, Zero-Float-Assertion,
Deterministic JSON Verifier for the Audited Full-Stack W2-COMP1 Composition
(AxiomMath/CollatzPositiveDensity Campaign).

Produces deterministic JSON on stdout (zero timestamps / runtime metadata):
  python3 -I W2_stdlib_comp1.py > W2_stdlib_comp1.json
  python3 -I W2_stdlib_comp1.py | cmp - W2_stdlib_comp1.json

Arithmetic & Rigor Guarantees:
  - 100% Python 3.10+ stdlib only: bisect, decimal, fractions, json, math (isqrt only).
  - ZERO third-party imports (no mpmath, no numpy, no scipy) and ZERO time import.
  - ZERO floating-point literals, casts, operations, or assertions anywhere.
  - Exact 200-bit outward-rounded dyadic floating-point intervals Iv(lm, le, hm, he)
    (~60 decimal digits, exact provable outward rounding for +, -, *, /, sqrt, ln,
    exp, pow, log2, pi, e) + exact fractions.Fraction + exact integer tables +
    outward-rounded Decimal (ROUND_FLOOR / ROUND_CEILING) formatting & checks.

Incorporates ALL 9 audited fixes from W2_audit_comp1.md (+ Module 3 rounding &
hygiene fixes):
  - Fix 4.1 (lc_const_sq): Clamp negative numerator to max(0, num) on Phase 3 knots
    (knots 0-2 have negative numerator) before dividing by log(d_J1).
  - Fix 4.2 (Prop. 6.9 Reachability B): Include +r_{d_Jc} <= (23/100)*d_Jc for
    X^{hi}_{d_Jc}(s_w) and certify log2(B_true) < 122 (<= 121.8447 Headline,
    <= 121.989 Rung 4).
  - Fix 4.3 (Lemma 6.8): Include +Delta_Jc in (Delta_Jc + 2*Delta_S_Jc + 10)/d_Jc
    < 37/1000 AND assert monotonicity for all j >= Jc (d_Jc > 1000).
  - Fix 4.4 (Prop. 6.11 + D3): Explicitly assert Lemma 16.3 at Q_term = (13/5)*d_j
    (< -1001 at Jc and ratio bound for all j >= Jc), assert 3^{k_j}/X < 2^{-60000}
    for all j >= Jc, AND assert T_j monotonicity for all j >= Jc.
  - Fix 4.5 (E1 C_acc, C_ord): Replace false +0.01 slack with exact M_coeff_true,
    explicitly assert Delta_S_Jc * ln(2) / D_Jc < 10^{-10}, assert intermediate
    state floor x_k >= 2^{0.28 D_r} >> 2^{39705}, certifying exact C_acc = 185,
    C_ord = 478 (Headline & Rung 4; Rung 1-2: 183/473; Rung 3: 185/477).
  - Fix 5.2 (Tier 0 1-step seed): Shift a_circ in {4*D0 + 2, 4*D0 + 3} and assert
    t_1 > 16^{D0} * t, E1 Condition (S), and D_A = 2^{2^{2^{68}}}.
  - Fix 5.1 (Tier 1 A1 Weyl): Full exact Fraction loop over ALL 51 intervals
    d = 1..51 including ALL 4 exponents (e0, e1, e3, e4), asserting full partition,
    failed_count == 0, m*(s_min - 1) > d0 + 20, certifying D_A = 2^{2^{2^{63}}}.
  - Fixes 6.1 & 6.2 (E2 Shifted Clock): Shift E2 binary clock to
    N = ceil(m * log2 3) + 1 (3^m * 2^{-N} <= 1/2), repairing BOTH Lemma 4.7' Abel
    sum (-43/100 slack) and Lemma 6.13' clipping (+21/20 slack, 3 -> 31/10 in Ch_hi
    and fA), certifying C0 = 36 Standalone (Z=29/1000), C0 = 84 Standalone (Z=2^{-29}),
    and C0 = 36 Composed (Z >= 0.000887).
  - Fix 6.3 (Uniform-in-t c*(t)): Certify exact small-t crossover (t in [2, 3277])
    and exact uniform-in-t density c*(t) = 1 / (t^2 * (1 + 2^{-C} * log t) * D_A)
    for C in [2, 2^{48}], strictly dominating t^{-25/11}/D_A for ALL t >= 2 with
    zero cost to D_A = 2^{2^{2^{50}}}.
  - Module 3 & Hygiene cleanups: Zero nearest-rounding intermediate arithmetic
    (all arithmetic inside exact outward-rounded Iv + Decimal ROUND_FLOOR/CEILING
    verification), explicit H0 >= 1, a0 < 1, lw < 1 and d_min_3b > 20, d_min_r4 > 20.
"""

import bisect
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
import json
from math import isqrt


# ==============================================================================
# EXACT 200-BIT OUTWARD-ROUNDED DYADIC INTERVAL ENGINE (~60 DECIMAL DIGITS)
# ==============================================================================

PREC = 200          # mantissa precision in bits (~60.2 decimal digits)
FP_SHIFT = 232      # fixed-point shift for elementary series (~69.8 decimal digits)
FP_ONE = 1 << FP_SHIFT
DEC_FMT_PREC = 90   # Decimal working precision for exact outward-rounded formatting


def _d_round_dn(m: int, e: int, p: int = PREC) -> tuple[int, int]:
    """Return exact dyadic (m', e') with m'*2^e' <= m*2^e and |m'|.bit_length() <= p."""
    if m == 0:
        return (0, 0)
    bl = abs(m).bit_length()
    if bl > p:
        s = bl - p
        m >>= s  # exact floor division for all signs in Python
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
        m = -((-m) >> s)  # exact ceil division for all signs in Python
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
    a1 = abs(m1)
    a2 = abs(m2)
    hi1 = a1.bit_length() + e1
    hi2 = a2.bit_length() + e2
    if hi1 != hi2:
        mag = 1 if hi1 > hi2 else -1
        return mag if m1 > 0 else -mag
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
        return _d_to_frac(self.lm, self.le) <= f <= _d_to_frac(self.hm, self.he)


def iv_max_hi(a: Iv, b: Iv) -> Iv:
    """Exact point interval at max(a.hi, b.hi)."""
    if _d_cmp(a.hm, a.he, b.hm, b.he) >= 0:
        return a.hi_iv()
    return b.hi_iv()


def iv_min_lo(a: Iv, b: Iv) -> Iv:
    """Exact point interval at min(a.lo, b.lo)."""
    if _d_cmp(a.lm, a.le, b.lm, b.le) <= 0:
        return a.lo_iv()
    return b.lo_iv()


def _iv_ln_ratio_ge1(num: int, den: int) -> Iv:
    """
    Exact Iv enclosing ln(num / den) where 1 <= num / den <= 3/2 (0 <= u <= 1/5).
    Uses fixed-point scale 2^232 and K = 48 terms: (1/5)^97 < 2^-225.
    """
    assert 0 < den <= num and 2 * num <= 3 * den
    if num == den:
        return Iv(0, 0, 0, 0)
    a = num - den
    b = num + den
    u_lo, rem = divmod(a << FP_SHIFT, b)
    u_hi = u_lo + (1 if rem else 0)
    u2_lo = (u_lo * u_lo) >> FP_SHIFT
    u2_hi = ((u_hi * u_hi) >> FP_SHIFT) + 1
    p_lo = u_lo
    p_hi = u_hi
    s_lo = 0
    s_hi = 0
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
    """Exact identity: 2 = (4/3)^2 * (9/8), so ln(2) = 2*ln(4/3) + ln(9/8)."""
    return Iv.from_int(2) * _iv_ln_ratio_ge1(4, 3) + _iv_ln_ratio_ge1(9, 8)


def _compute_pi_iv() -> Iv:
    """Exact Machin identity: pi = 16*atan(1/5) - 4*atan(1/239) via alternating series."""
    def atan_inv_q(q: int, terms: int) -> tuple[int, int]:
        S = 248
        q2 = q * q
        p_q = q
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
        rem_hi = (1 << S) // ((2 * terms + 1) * p_q) + 1
        return (cur_lo - rem_hi, cur_hi + rem_hi)

    a5_lo, a5_hi = atan_inv_q(5, 60)      # (1/5)^121 < 2^-280
    a239_lo, a239_hi = atan_inv_q(239, 18)  # (1/239)^37 < 2^-292
    pi_lo = _d_round_dn(16 * a5_lo - 4 * a239_hi, -248)
    pi_hi = _d_round_up(16 * a5_hi - 4 * a239_lo, -248)
    return Iv(pi_lo[0], pi_lo[1], pi_hi[0], pi_hi[1])


LN2_IV = _compute_ln2_iv()
PI_IV = _compute_pi_iv()
INV_LN2_IV = Iv.from_int(1) / LN2_IV


def _iv_ln_dyadic(m: int, e: int) -> Iv:
    """Exact Iv enclosing ln(m * 2^e) for any m > 0, e in Z."""
    assert m > 0
    bl = m.bit_length()
    if 2 * m > (3 << (bl - 1)):
        k = e + bl
        ln_r = -_iv_ln_ratio_ge1(1 << bl, m)
    else:
        k = e + bl - 1
        ln_r = _iv_ln_ratio_ge1(m, 1 << (bl - 1))
    if k == 0:
        return ln_r
    return Iv.from_int(k) * LN2_IV + ln_r


def iv_ln(x: Iv) -> Iv:
    """Exact outward-rounded natural logarithm of strictly positive interval x."""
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
    if e >= -FP_SHIFT:
        y_lo = m << (FP_SHIFT + e)
        y_hi = y_lo
    else:
        sh = -(FP_SHIFT + e)
        y_lo = m >> sh
        y_hi = -((-m) >> sh)
    assert y_hi <= (FP_ONE >> 4), f"Argument too large for exp_unit: y_hi={y_hi}"
    t_lo = FP_ONE
    t_hi = FP_ONE
    s_lo = FP_ONE
    s_hi = FP_ONE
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
    """Exact Iv enclosing exp(m * 2^e) for any dyadic m * 2^e."""
    if m == 0:
        return Iv(1, 0, 1, 0)
    if _d_cmp(m, e, -100000, 0) < 0:
        # Since e > 2, exp(x) < 2^-100000 for all x < -100000.
        return Iv(0, 0, 1, -100000)
    x_iv = Iv.from_dyadic(m, e)
    k_iv = x_iv * INV_LN2_IV
    half_iv = Iv(1, -1, 1, -1)
    k = (k_iv + half_iv).floor_lo_int()
    r_iv = x_iv - Iv.from_int(k) * LN2_IV
    r4 = Iv(r_iv.lm, r_iv.le - 4, r_iv.hm, r_iv.he - 4)
    assert _d_cmp(r4.hm, r4.he, 1, -4) <= 0 and _d_cmp(r4.lm, r4.le, -1, -4) >= 0

    def exp_small_point(pm: int, pe: int) -> Iv:
        if pm >= 0:
            v = _iv_exp_unit_nonneg(pm, pe)
        else:
            v = Iv.from_int(1) / _iv_exp_unit_nonneg(-pm, pe)
        return v.sq().sq().sq().sq()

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
    """Exact integer power for strictly positive interval x."""
    assert x.lm > 0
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
    """
    Convert exact dyadic m * 2^e to Decimal with exact directed rounding
    (ROUND_FLOOR or ROUND_CEILING). Uses repeated squaring of Decimal(2) when
    |e| is large so no giant integers are built.
    """
    if m == 0:
        return Decimal(0)
    if abs(e) <= 2000:
        with localcontext() as ctx:
            ctx.prec = prec
            ctx.rounding = rounding_mode
            if e >= 0:
                return Decimal(m) * Decimal(1 << e)
            return Decimal(m) / Decimal(1 << (-e))
    # For huge |e|, compute 2^|e| with outward rounding in Decimal
    neg_m = m < 0
    need_pow_up = (not neg_m and rounding_mode == ROUND_CEILING) or (neg_m and rounding_mode == ROUND_FLOOR)
    with localcontext() as ctx:
        ctx.prec = prec + 20
        if e > 0:
            ctx.rounding = ROUND_CEILING if need_pow_up else ROUND_FLOOR
            p2 = Decimal(1)
            base = Decimal(2)
            k = e
            while k:
                if k & 1:
                    p2 *= base
                k >>= 1
                if k:
                    base *= base
            ctx.prec = prec
            ctx.rounding = rounding_mode
            return Decimal(m) * p2
        else:
            # Dividing by 2^(-e): flip rounding of denominator!
            ctx.rounding = ROUND_FLOOR if need_pow_up else ROUND_CEILING
            p2 = Decimal(1)
            base = Decimal(2)
            k = -e
            while k:
                if k & 1:
                    p2 *= base
                k >>= 1
                if k:
                    base *= base
            ctx.prec = prec
            ctx.rounding = rounding_mode
            return Decimal(m) / p2


def fmt_dec_frac(f: Fraction, digits: int, round_up: bool) -> str:
    """Exact outward-rounded fixed-point decimal string of a Fraction via Decimal."""
    rmode = ROUND_CEILING if round_up else ROUND_FLOOR
    q = Decimal(1).scaleb(-digits)
    with localcontext() as ctx:
        ctx.prec = max(DEC_FMT_PREC, digits + 30)
        ctx.rounding = rmode
        d = Decimal(f.numerator) / Decimal(f.denominator)
        return format(d.quantize(q, rounding=rmode), "f")


def fmt_iv_lo(x: Iv, digits: int = 8) -> str:
    """Outward-rounded downward fixed-point decimal string for Iv lower endpoint."""
    q = Decimal(1).scaleb(-digits)
    d = _dec_dyadic(x.lm, x.le, ROUND_FLOOR, prec=max(DEC_FMT_PREC, digits + 30))
    with localcontext() as ctx:
        ctx.prec = max(DEC_FMT_PREC, digits + 30)
        ctx.rounding = ROUND_FLOOR
        return format(d.quantize(q, rounding=ROUND_FLOOR), "f")


def fmt_iv_hi(x: Iv, digits: int = 8) -> str:
    """Outward-rounded upward fixed-point decimal string for Iv upper endpoint."""
    q = Decimal(1).scaleb(-digits)
    d = _dec_dyadic(x.hm, x.he, ROUND_CEILING, prec=max(DEC_FMT_PREC, digits + 30))
    with localcontext() as ctx:
        ctx.prec = max(DEC_FMT_PREC, digits + 30)
        ctx.rounding = ROUND_CEILING
        return format(d.quantize(q, rounding=ROUND_CEILING), "f")


def fmt_iv_sci_hi(x: Iv, sig: int = 6) -> str:
    """Outward-rounded upward scientific-notation string for non-negative Iv."""
    assert x.hm >= 0
    if x.hm == 0:
        return "0"
    d = _dec_dyadic(x.hm, x.he, ROUND_CEILING, prec=DEC_FMT_PREC)
    with localcontext() as ctx:
        ctx.prec = sig
        ctx.rounding = ROUND_CEILING
        ds = +d  # rounds to sig significant digits upward
    return format(ds, f".{sig - 1}e")


def fmt_iv_sci_lo(x: Iv, sig: int = 6) -> str:
    """Outward-rounded downward scientific-notation string for strictly positive Iv."""
    assert x.lm > 0
    d = _dec_dyadic(x.lm, x.le, ROUND_FLOOR, prec=DEC_FMT_PREC)
    with localcontext() as ctx:
        ctx.prec = sig
        ctx.rounding = ROUND_FLOOR
        ds = +d
    return format(ds, f".{sig - 1}e")


def self_test_iv_engine() -> None:
    """Verify exact outward-rounded Iv & Decimal invariants against 30+ digit constants."""
    assert PI_IV.gt(Iv.from_frac(Fraction(31415926535897932384626433832795, 10 ** 31)))
    assert PI_IV.lt(Iv.from_frac(Fraction(31415926535897932384626433832796, 10 ** 31)))
    assert LN2_IV.gt(Iv.from_frac(Fraction(69314718055994530941723212145817, 10 ** 32)))
    assert LN2_IV.lt(Iv.from_frac(Fraction(69314718055994530941723212145818, 10 ** 32)))
    assert LN3_IV.gt(Iv.from_frac(Fraction(10986122886681096913952452369225, 10 ** 31)))
    assert LN3_IV.lt(Iv.from_frac(Fraction(10986122886681096913952452369226, 10 ** 31)))
    assert E_IV.gt(Iv.from_frac(Fraction(27182818284590452353602874713526, 10 ** 31)))
    assert E_IV.lt(Iv.from_frac(Fraction(27182818284590452353602874713527, 10 ** 31)))
    assert E_IV.gt(Iv.from_int(2))
    rt3 = iv_exp(iv_ln(Iv.from_int(3)))
    assert rt3.contains_frac(Fraction(3, 1))
    assert (rt3.hi_iv() - rt3.lo_iv()).lt(Iv.pow2(-175))
    sq2 = Iv.from_int(2).sqrt().sq()
    assert sq2.contains_frac(Fraction(2, 1))
    assert (sq2.hi_iv() - sq2.lo_iv()).lt(Iv.pow2(-185))
    prod = iv_exp(Iv.from_int(-1000)) * iv_exp(Iv.from_int(1000))
    assert prod.contains_frac(Fraction(1, 1))
    # Verify Decimal outward-rounding invariants
    f_test = Fraction(1, 3)
    assert fmt_dec_frac(f_test, 6, round_up=False) == "0.333333"
    assert fmt_dec_frac(f_test, 6, round_up=True) == "0.333334"
    assert fmt_dec_frac(-f_test, 6, round_up=False) == "-0.333334"
    assert fmt_dec_frac(-f_test, 6, round_up=True) == "-0.333333"


# ==============================================================================
# MODULE 0: EXACT ELEMENTARY CONSTANTS & RATIONAL ENCLOSURES
# ==============================================================================

assert 3 ** 15601 < (1 << 24727)
assert 3 ** 15601 > (1 << 24726)
LOG2_3_HI = Fraction(24727, 15601)
LOG2_43_LO = Fraction(2, 1) - LOG2_3_HI  # 6475 / 15601

assert 3 ** 100000 > (1 << 158496)
LOG2_3_LO = Fraction(158496, 100000)
LOG2_43_HI = Fraction(2, 1) - LOG2_3_LO

assert 3 ** 200 < (1 << 317)

# Lau baseline check
D0_LAU = 5 * (1 << 160)
assert 4 * 200 + 317 * D0_LAU < 200 * (1 << 163)
assert 4 * 200 + 317 * D0_LAU > 200 * (1 << 162)


def frac_log_bounds(y: Fraction, N: int = 55) -> tuple[Fraction, Fraction]:
    """Exact rational series enclosure of ln(y) for y >= 1 (Lau Lemma A.1(2))."""
    assert y >= 1
    if y == 1:
        return Fraction(0), Fraction(0)
    r = (y - 1) / (y + 1)
    r2 = r * r
    s = Fraction(0)
    term = r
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

_e_lo = Fraction(0)
_fact = 1
for _k in range(25):
    if _k > 0:
        _fact *= _k
    _e_lo += Fraction(1, _fact)
E_HI = _e_lo + Fraction(1, 24 * _fact)
assert E_IV.lt(Iv.from_frac(E_HI))


def frac_exp_neg_hi(x: Fraction, terms: int = 40) -> Fraction:
    """Exact rational UPPER bound on exp(-x) for x >= 0 via partial sum of exp(x)."""
    assert x >= 0
    s = Fraction(1)
    t = Fraction(1)
    for k in range(1, terms + 1):
        t = t * x / k
        s += t
    return Fraction(1) / s


def frac_log3_hi(n: int) -> Fraction:
    """Exact rational UPPER bound on log_3(n) for positive integer n."""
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
    """Exact rational UPPER bound on log_3(x) for x > 0."""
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


# Exact Fourier profiles from Lau (Thm. 14.6), B6 (W2-AUDIT-B5B6 repaired), and B5 (W2_stdlib_B5)
# Note: B5 DF_o = 17089923393354 >= 17089923120976 (W2_stdlib_B5.json o-R2), strictly conservative.
FOURIER_PROFILES = {
    "Lau": dict(
        DF_b=535450934240100,
        A_b=Fraction(17, 10),
        DF_o=2520129694230262480456458703308924761123561210,
        A_o=Fraction(21193, 10000),
    ),
    "B6": dict(
        DF_b=323617560064,
        A_b=Fraction(17, 10),
        DF_o=234970495554960,
        A_o=Fraction(21193, 10000),
    ),
    "B5": dict(
        DF_b=102405306002,
        A_b=Fraction(17, 10),
        DF_o=17089923393354,
        A_o=Fraction(21193, 10000),
    ),
}

C0_OFF = Fraction(193, 100)  # 1.93
c0_OFF = Fraction(31, 20)    # 1.55
X_CUT_OFF = 20
b_OFF = 3 * c0_OFF - 1       # 73/20
N0_MIN = 1 << 60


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
    return [
        (p[i] if i < len(p) else Fraction(0)) + (q[i] if i < len(q) else Fraction(0))
        for i in range(n)
    ]


def _poly_shift(p: list[Fraction], shift: Fraction) -> list[Fraction]:
    res = [Fraction(0)]
    y_plus_s = [shift, Fraction(1)]
    pow_ys = [Fraction(1)]
    for coeff in p:
        res = _poly_add(res, [coeff * c for c in pow_ys])
        pow_ys = _poly_mul(pow_ys, y_plus_s)
    return res


def verify_module_1_lemma_4_3() -> dict:
    """
    100% pure-integer / exact-Fraction proof of upgraded Lemma 4.3:
      P(off(W_<=n) >= x) <= (193/100) / (x + 31/20)  for ALL n >= 0, x >= 0.
    Uses 5120 bins on [0, 20) with exact continuity stitch U(20^-) = U(20) = 193/2155
    and analytic tail polynomial (K_SUB = 5) on [20, infty).
    """
    # 1A. Analytic tail step for ALL x >= 20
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
    assert all(c > 0 for c in tail_diff_shifted), "Analytic Lemma 4.3 tail polynomial failed!"

    # 1B. Pure-integer construction of 5120-bin table T_off on [0, 20) with exact stitch at x = 20
    SPU_OFF = 256
    M_OFF = X_CUT_OFF * SPU_OFF  # 5120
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

    # Precompute transitions per k for fast pure-integer candidate construction
    trans = []
    for k in range(M_OFF):
        const_sum = tail_ulp_50
        row = []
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

    # Pure-integer monotone fixed-point solver (zero float!)
    T_off = [max(U_AT_CUT_CEIL, cap_off[k]) for k in range(M_OFF)]
    T_off[0] = SCALE_OFF
    for _ in range(160):
        nT = [0] * M_OFF
        nT[0] = SCALE_OFF
        for k in range(1, M_OFF - 1):
            s, row = trans[k]
            for a, mask, idx_y in row:
                s += (T_off[idx_y] + mask) >> a
            if s > cap_off[k]:
                s = cap_off[k]
            if s < U_AT_CUT_CEIL:
                s = U_AT_CUT_CEIL
            nT[k] = s
        nT[M_OFF - 1] = cap_off[M_OFF - 1]
        for k in range(M_OFF - 3, -1, -1):
            if nT[k] < nT[k + 1]:
                nT[k] = nT[k + 1]
        T_off = nT

    # Add tiny margin (+ 5/10^6 relative to SCALE_OFF), enforce monotonicity & cap, then exact-relax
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

    # 1C. INDEPENDENT EXACT INTEGER/RATIONAL VERIFICATION OF ALL DEFINING CONDITIONS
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
    # Exact continuity stitch at x = 20 - 1/256: T_off[M_OFF - 2] / SCALE_OFF >= U_AT_CUT = 193/2155
    assert T_off[M_OFF - 2] * U_AT_CUT.denominator >= U_AT_CUT.numerator * SCALE_OFF
    for k in range(M_OFF - 1):
        if k > 0:
            assert T_off[k] <= T_off[k - 1], f"Monotonicity failed at k={k}"
        assert T_off[k] <= cap_off[k], f"Cap failed at k={k}"
        assert Fraction(T_off[k], SCALE_OFF) <= C0_OFF / (Fraction(k + 1, SPU_OFF) + c0_OFF)
    for k in range(M_OFF):
        acc = eval_off_rhs_int(T_off, k)
        if k == M_OFF - 1:
            assert acc <= cap_off[M_OFF - 1]
            assert Fraction(acc, SCALE_OFF) <= U_AT_CUT
        else:
            assert acc <= T_off[k], f"Lemma 4.3 recursion failed at k={k}"

    return {
        "envelope": "(193/100)/(x + 31/20)",
        "bins": M_OFF,
        "spu": SPU_OFF,
        "scale_pow2": 60,
        "x_cut": X_CUT_OFF,
        "U_at_cut_exact": str(U_AT_CUT),
        "exact_stitch_zero_upward_jump": True,
        "analytic_tail_k_sub": K_SUB,
        "analytic_tail_all_positive": True,
        "all_5120_bins_verified": True,
    }


# ==============================================================================
# MODULE 2: EXACT STDLIB INT64 JOINT-LAW DP & TWO-SIDED WINDOWS (AUDIT FIX 2)
# ==============================================================================

def verify_module_2_windows() -> tuple[dict, dict, dict, dict]:
    """
    Pure-stdlib exact integer joint-law DP (G = 4649 grid points, scale 2^56,
    int64 headroom < 2^58 asserted on every sweep):
      - Y0_lo: stationary lower bound valid for ALL D >= 0
      - Y0_hi: honest D = 1 start (Y0_hi[0] = 0, Y0_hi[1:] = 2^56), 120 sweeps
        -> valid for D >= 121; plus q <= 13 backward recursion -> valid for ALL D >= 134!
    Certifies Lau q=8 (self-certified + cross-check vs Lau Lemma A.10), A6 q=8, and W2 q=13.
    """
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
    assert J_SCALE * 64 < (1 << 63) - 1  # strict int64 safety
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
        pos_row = pre_pos[am1]
        ilo_row = pre_ilo[am1]
        ihi_row = pre_ihi[am1]
        abv_lo_row = pre_abv_lo[am1]
        abv_hi_row = pre_abv_hi[am1]
        tail_lo_row = pre_tail_lo[am1]
        for k in range(G_J):
            rhs = p2 * grid_num[k] - RES_J
            if rhs <= 0:
                continue
            pos_row[k] = True
            j_lo = bisect.bisect_right(grid_num_3, rhs) - 1
            if j_lo >= G_J - 1:
                abv_lo_row[k] = True
                ilo_row[k] = G_J - 1
                num_sub = 193 * 60 * RES_J * J_SCALE
                den_sub = 100 * (20 * rhs + 93 * RES_J)
                v_t = J_SCALE - (num_sub + den_sub - 1) // den_sub
                tail_lo_row[k] = v_t if v_t > 0 else 0
            else:
                ilo_row[k] = j_lo
            j_hi = bisect.bisect_left(grid_num_3, rhs)
            if j_hi >= G_J:
                abv_hi_row[k] = True
                ihi_row[k] = G_J - 1
            else:
                ihi_row[k] = j_hi

    # 2A. Exact stationary lower bound Y0_lo (valid for ALL D >= 0)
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
        la = lo_active[k]
        lb = lo_abv[k]
        ha = hi_active[k]
        hc = tail_hi_add
        for a in range(1, A_MAX_J + 1):
            am1 = a - 1
            if not pre_pos[am1][k]:
                continue
            if pre_abv_lo[am1][k]:
                lb.append((a, pre_tail_lo[am1][k]))
            else:
                la.append((a, pre_ilo[am1][k]))
            mask = (1 << a) - 1
            if pre_abv_hi[am1][k]:
                hc += (J_SCALE + mask) >> a
            else:
                ha.append((a, mask, pre_ihi[am1][k]))
        hi_abv_const[k] = hc

    Y0_lo = list(base_lo)
    y0_lo_sweeps = 0
    for sweep in range(1, 221):
        y0_lo_sweeps = sweep
        y_last = Y0_lo[G_J - 1]
        new_Y = [0] * G_J
        prev_v = 0
        changed = False
        for k in range(G_J):
            acc = 0
            for a, ilo in lo_active[k]:
                acc += Y0_lo[ilo] >> a
            for a, tlo in lo_abv[k]:
                acc += (y_last if y_last >= tlo else tlo) >> a
            assert acc < (1 << 58)  # int64 headroom check
            v = Y0_lo[k]
            if acc > v:
                v = acc
            if prev_v > v:
                v = prev_v
            new_Y[k] = v
            prev_v = v
            if v != Y0_lo[k]:
                changed = True
        Y0_lo = new_Y
        if not changed:
            break

    # Independent verification of EVERY defining inequality of Y0_lo
    assert Y0_lo[0] >= 0
    for k in range(1, G_J):
        assert Y0_lo[k - 1] <= Y0_lo[k]
    y_last = Y0_lo[G_J - 1]
    for k in range(G_J):
        acc = 0
        for a, ilo in lo_active[k]:
            acc += Y0_lo[ilo] >> a
        for a, tlo in lo_abv[k]:
            acc += (y_last if y_last >= tlo else tlo) >> a
        assert Y0_lo[k] <= (base_lo[k] if base_lo[k] >= acc else acc)

    # 2B. Exact level-0 upper bound Y0_hi (Audit Fix 2: honest D = 1 start, 120 sweeps -> D >= 121!)
    Y0_hi = [J_SCALE] * G_J
    Y0_hi[0] = 0  # Exact for D = 1: off(W_<=1) = 2^{-a1} > 0!
    for _ in range(120):
        new_Y = [0] * G_J
        prev_v = 0
        for k in range(1, G_J):
            acc = hi_abv_const[k]
            for a, mask, ihi in hi_active[k]:
                acc += (Y0_hi[ihi] + mask) >> a
            assert acc < (1 << 58)  # int64 headroom check
            v = acc if acc <= J_SCALE else J_SCALE
            if prev_v > v:
                v = prev_v
            new_Y[k] = v
            prev_v = v
        Y0_hi = new_Y

    for k in range(G_J):
        assert Y0_lo[k] <= Y0_hi[k]

    # 2C. Sparse memoized exact integer evaluators for rho_q, Y_q^lo, Y_q^hi
    SHIFT_R = 45
    rho_memo: dict[tuple[int, int], int] = {}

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
            p2 = pow(2, a, mod)
            rp = ((p2 * r - 1) % mod) // 3
            tot += (3 * certify_rho_ub(m - 1, rp) + (1 << a) - 1) >> a
        rho_memo[key] = tot
        return tot

    lo_memo: dict[tuple[int, int, int], int] = {}
    hi_memo: dict[tuple[int, int, int], int] = {}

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
            kp = pre_ilo[a - 1][k]
            p2 = pow(2, a, mod)
            rp = ((p2 * r - 1) % mod) // 3
            s += certify_Y_lo(q - 1, rp, kp) >> a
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
            p2 = pow(2, a, mod)
            rp = ((p2 * r - 1) % mod) // 3
            if pre_abv_hi[a - 1][k]:
                ru = certify_rho_ub(q - 1, rp)
                den_m = (3 ** (q - 1)) << SHIFT_R
                v = (ru * J_SCALE + den_m - 1) // den_m
            else:
                kp = pre_ihi[a - 1][k]
                v = certify_Y_hi(q - 1, rp, kp)
            s += (v + (1 << a) - 1) >> a
        hi_memo[key] = s
        return s

    def certify_window(label: str, q: int, y_star: int, k_lo: int, k_hi: int) -> dict:
        y_lo_val = certify_Y_lo(q, y_star, k_hi)
        y_hi_val = certify_Y_hi(q, y_star, k_lo) if k_lo > 0 else 0
        diff = y_lo_val - y_hi_val
        assert diff > 0, f"Window {label} non-positive!"
        M0_lo = Fraction(diff * (3 ** q), J_SCALE)
        w_frac = Fraction(k_hi - k_lo, RES_J)
        rho_ub = Fraction(certify_rho_ub(q, y_star), 1 << SHIFT_R)
        dens = M0_lo / w_frac
        return dict(
            label=label,
            q=q,
            y_star=y_star,
            k_lo=k_lo,
            k_hi=k_hi,
            x_lo=Fraction(k_lo, RES_J),
            x_hi=Fraction(k_hi, RES_J),
            width=w_frac,
            M0_lo=M0_lo,
            rho_ub=rho_ub,
            dens=dens,
        )

    # Self-certified Lau q=8 window (zero external constant assumed) + cross-check vs Lau Lemma A.10!
    win_lau_self = certify_window("Lau q=8 self-certified", 8, 6275, 0, 384)
    lau_paper_M0 = Fraction(6561 * 617014680840434, 1 << 62)
    lau_q8_hi = Fraction(certify_Y_hi(8, 6275, 384) * (3 ** 8), J_SCALE)
    assert win_lau_self["M0_lo"] <= lau_q8_hi
    assert lau_paper_M0 <= lau_q8_hi
    assert win_lau_self["M0_lo"] >= Fraction(87, 100)

    win_a6_q8 = certify_window("A6 q=8 window", 8, 4412, 304, 320)
    win_w2_q13 = certify_window("W2-COMP1 q=13 window", 13, 1205075, 304, 322)

    assert win_a6_q8["dens"] > Fraction(286, 100)
    assert Fraction(1285885, 10 ** 7) < win_w2_q13["M0_lo"] < Fraction(1285886, 10 ** 7)
    assert Fraction(3657628, 10 ** 6) < win_w2_q13["dens"] < Fraction(3657630, 10 ** 6)
    assert Fraction(178732, 10 ** 5) < win_w2_q13["rho_ub"] < Fraction(178734, 10 ** 5)

    def _win_json(w: dict) -> dict:
        return {
            "label": w["label"],
            "q": w["q"],
            "y_star": w["y_star"],
            "interval": f"({w['x_lo']}, {w['x_hi']}]" if w["k_lo"] > 0 else f"[0, {w['x_hi']}]",
            "width": str(w["width"]),
            "M0_lo_dec_lo": fmt_dec_frac(w["M0_lo"], 7, round_up=False),
            "density_lo_dec_lo": fmt_dec_frac(w["dens"], 6, round_up=False),
            "rho_ub_dec_hi": fmt_dec_frac(w["rho_ub"], 5, round_up=True),
        }

    meta = {
        "grid_points": G_J,
        "res": RES_J,
        "scale_pow2": 56,
        "A_max": A_MAX_J,
        "y0_lo_sweeps_to_stationary": y0_lo_sweeps,
        "y0_hi_init_D": 1,
        "y0_hi_sweeps": 120,
        "certified_for_D_ge": 134,
        "int64_headroom_lt_2_58_verified": True,
        "lau_lemma_A10_M0_dec": fmt_dec_frac(lau_paper_M0, 7, round_up=False),
        "lau_q8_M0_hi_dec_hi": fmt_dec_frac(lau_q8_hi, 7, round_up=True),
        "lau_lemma_A10_le_Y_hi": True,
        "windows": {
            "lau_q8": _win_json(win_lau_self),
            "a6_q8": _win_json(win_a6_q8),
            "w2_q13": _win_json(win_w2_q13),
        },
    }
    return win_lau_self, win_a6_q8, win_w2_q13, meta


# ==============================================================================
# MODULE 3: LEMMA 4.6(2) AT n_0 = 2^60 & 2^63 + SHIFTED-CLOCK LAYER-CAKE ENGINE
# ==============================================================================

def verify_module_3_lemma_4_6() -> dict:
    """
    100% pure outward-rounded Iv verification of Lemma 4.6(1)-(2) with
    N = ceil(n log2 3) + 40, q = ceil(800 log n), eps = 10^{-3} for ALL n >= 2^{60}
    and n >= 2^{63}, with ZERO intermediate nearest-rounding operations (fixing
    W2_audit_comp1.md Module 3 L555-559, 609-610, 621 nits) PLUS explicit Decimal
    ROUND_FLOOR / ROUND_CEILING cross-check of the algebraic bounds!
    """
    # Verify Lemma 4.6(1) constant (49 + 51*sqrt(3)) / (100*sqrt(2)) < 39/40
    c46_iv = (Iv.from_int(49) + Iv.from_int(51) * Iv.from_int(3).sqrt()) / (
        Iv.from_int(100) * Iv.from_int(2).sqrt()
    )
    assert c46_iv.lt(Iv.from_frac(Fraction(39, 40)))

    # Verify 800 * ln(40/39) > 20.25
    assert (Iv.from_int(800) * iv_ln(Iv.from_frac(Fraction(40, 39)))).gt(
        Iv.from_frac(Fraction(2025, 100))
    )

    out = {}
    for exp_n, target_C in ((60, Fraction(1940, 1000)), (63, Fraction(1935, 1000))):
        n_int = 1 << exp_n
        n_iv = Iv.from_int(n_int)
        logn_iv = iv_ln(n_iv)
        q_iv = Iv.from_int(800) * logn_iv + Iv.from_int(1)
        h_iv = (Iv.from_int(128) * n_iv * logn_iv).sqrt() + Iv.from_int(1)
        N_lo_iv = Iv.from_frac(LOG2_3_LO) * n_iv + Iv.from_int(40)
        N_up_iv = Iv.from_frac(LOG2_3_HI) * n_iv + Iv.from_int(41)

        # 1. Lemma 4.6(1) hypothesis: (N/2 + h + 2)/(N - q) < 501/1000 < 51/100
        p_iv = (N_up_iv / Iv.from_int(2) + h_iv + Iv.from_int(2)) / (N_lo_iv - q_iv)
        assert p_iv.lt(Iv.from_frac(Fraction(501, 1000)))
        assert p_iv.lt(Iv.from_frac(Fraction(51, 100)))

        # 2. k_+ < (4/5)*n and k_- > 0
        kplus_iv = (N_up_iv + Iv.from_int(1)) / Iv.from_int(2) + h_iv + Iv.from_int(1)
        kminus_iv = (N_lo_iv + Iv.from_int(1)) / Iv.from_int(2) - h_iv - Iv.from_int(1)
        assert kplus_iv.lt(n_iv * Iv.from_frac(Fraction(4, 5)))
        assert kminus_iv.gt(Iv.from_int(0))

        # Explicit outward-rounded Decimal (ROUND_CEILING / ROUND_FLOOR) cross-check of
        # the algebraic bounds (Module 3 L555-559, 609-610, 621 cleanup!)
        logn_dec_hi = _dec_dyadic(logn_iv.hm, logn_iv.he, ROUND_CEILING, prec=70)
        with localcontext() as ctx:
            ctx.prec = 70
            ctx.rounding = ROUND_CEILING
            n_dec = Decimal(n_int)
            q_dec_hi = Decimal(800) * logn_dec_hi + Decimal(1)
            h_dec_hi = (Decimal(128) * n_dec * logn_dec_hi).sqrt() + Decimal(1)
            N_dec_hi = (Decimal(LOG2_3_HI.numerator) * n_dec) / Decimal(LOG2_3_HI.denominator) + Decimal(41)
            kplus_dec_hi = (N_dec_hi + Decimal(1)) / Decimal(2) + h_dec_hi + Decimal(1)
            ctx.rounding = ROUND_FLOOR
            N_dec_lo = (Decimal(LOG2_3_LO.numerator) * n_dec) / Decimal(LOG2_3_LO.denominator) + Decimal(40)
            denom_dec_lo = N_dec_lo - q_dec_hi
            n_80_dec_lo = (Decimal(4) * n_dec) / Decimal(5)
            ctx.rounding = ROUND_CEILING
            p_dec_hi = (N_dec_hi / Decimal(2) + h_dec_hi + Decimal(2)) / denom_dec_lo
            assert p_dec_hi < Decimal("0.501")
            assert kplus_dec_hi < n_80_dec_lo

        # 3. Hoeffding exponent 2*h^2 / (N * log n) > 160 >> 16
        hoeff_ratio = (Iv.from_int(256) * n_iv * logn_iv) / (N_up_iv * logn_iv)
        assert hoeff_ratio.gt(Iv.from_int(160))

        # 4. Radon-Nikodym factor (pure Iv!)
        rn_iv = iv_exp(q_iv * (q_iv + Iv.from_int(2) * h_iv + Iv.from_int(4)) / (N_lo_iv - q_iv))

        # 5. Convexity of (x + 31/20)/sqrt(x) on [0.385, 2*n^2] bounded by (3/2)*n
        x_lo_end = Iv.from_frac(Fraction(385, 1000))
        c0_iv = Iv.from_frac(c0_OFF)
        g_lo_end = (x_lo_end + c0_iv) / x_lo_end.sqrt()
        two_n2 = Iv.from_int(2) * n_iv.sq()
        g_hi_end = (two_n2 + c0_iv) / two_n2.sqrt()
        assert g_lo_end.lt(g_hi_end)
        assert g_hi_end.lt(Iv.from_frac(Fraction(3, 2)) * n_iv)

        # 6. Tail bound < 10^{-100}
        tail_iv = (
            Iv.from_int(40)
            * Iv.from_int(1000).sqrt()
            * (Iv.from_frac(Fraction(3, 2)) * n_iv)
            * iv_pow_frac(n_iv, Fraction(-81, 4))
        )
        assert tail_iv.lt(Iv.from_frac(Fraction(1, 10 ** 100)))

        # 7. Effective conditional offset constant C_cond
        eps_iv = Iv.from_frac(Fraction(1, 1000))
        C_cond_iv = (rn_iv / (Iv.from_int(1) - eps_iv)) * Iv.from_frac(C0_OFF) + tail_iv
        assert C_cond_iv.lt(Iv.from_frac(target_C))

        out[f"n_2_pow_{exp_n}"] = {
            "n_exp2": exp_n,
            "p_hi_ub": fmt_iv_hi(p_iv, 7),
            "RN_ub": fmt_iv_hi(rn_iv, 7),
            "C_cond_ub": fmt_iv_hi(C_cond_iv, 6),
            "target_C_cond": str(target_C),
            "decimal_outward_crosscheck_passed": True,
        }

    out["lemma_4_6_1_const_lt_39_40"] = True
    return out


def get_C_cond_iv(n_int: int) -> Iv:
    assert n_int >= N0_MIN
    if n_int >= (1 << 63):
        return Iv.from_frac(Fraction(1935, 1000))
    return Iv.from_frac(Fraction(1940, 1000))


def iv_layercake_step(
    m_int: int, n_int: int, DF_int: int, A_frac: Fraction, X_exp_frac: Fraction
) -> tuple[Iv, Iv]:
    """
    100% pure outward-rounded Iv upper bounds (L2_ret_hi, L1_rest_hi) for ONE local
    mixing step (m_int, n_int) with shifted clock N = ceil(n log2 3) + 40 and ZERO
    nearest-rounding intermediate operations!
    """
    assert m_int >= N0_MIN and n_int > m_int
    n_iv = Iv.from_int(n_int)
    N_up = n_iv * Iv.from_frac(LOG2_3_HI) + Iv.from_int(41)
    h_up = (Iv.from_int(128) * n_iv * iv_ln(n_iv)).sqrt() + Iv.from_int(1)
    kplus_up = (N_up + Iv.from_int(1)) / Iv.from_int(2) + h_up + Iv.from_int(1)
    sd_lo = Iv.from_int(m_int + 2) - kplus_up
    assert sd_lo.ge_iv(Iv.pow2(35)), f"s - d < 2^35 at m={m_int}, n={n_int}"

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
    ret = Lam * sum_pd * head
    return ret.hi_iv(), rest.hi_iv()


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
    s2 = Iv.from_int(0)
    rL1 = Iv.from_int(0)
    for i in range(len(knots) - 1):
        ret_u, rest_u = iv_layercake_step(knots[i], knots[i + 1], DF_int, A_frac, X_exp_frac)
        s2 = s2 + ret_u.sq()
        rL1 = rL1 + rest_u
    return s2.sqrt().hi_iv(), rL1.hi_iv()


def iv_exact_tilt_deficit(d_int: int, x_int: int) -> Iv:
    """Rigorous Iv upper bound on P(|deg_d(W) - 2d| >= x_int) via exact tilt theta = x/(2d+x)."""
    d_iv = Iv.from_int(d_int)
    x_iv = Iv.from_int(x_int)
    th = x_iv / (Iv.from_int(2) * d_iv + x_iv)
    assert th.gt(Iv.from_int(0)) and th.lt(Iv.from_int(1))
    one = Iv.from_int(1)
    val = Iv.from_int(2) * iv_exp(-x_iv * iv_ln(one + th) - d_iv * iv_ln(one - th.sq()))
    return val.hi_iv()


def iv_cumdeg_deficit_sum(d_int: int, u_int: int) -> Iv:
    """Rigorous Iv upper bound on sum_{Delta=-M}^M (1 - mass(V_r^{(Delta)}))."""
    d_iv = Iv.from_int(d_int)
    x_iv = Iv.from_int(u_int + 1)
    g_val = x_iv.sq() / (Iv.from_int(4) * d_iv + Iv.from_int(2) * x_iv)
    gp_val = (x_iv * (Iv.from_int(4) * d_iv + x_iv)) / (
        Iv.from_int(2) * (Iv.from_int(2) * d_iv + x_iv).sq()
    )
    assert gp_val.gt(Iv.from_int(0))
    val = Iv.from_int(2) * iv_exp(-g_val) * (Iv.from_int(1) + Iv.from_int(1) / gp_val)
    return val.hi_iv()


# ==============================================================================
# MODULE 4: PARAMETRIC END-TO-END PROPAGATION & DOWNSTREAM CERTIFIER (FIXES 4.1-4.5)
# ==============================================================================

def certify_composed_theorem(
    name: str,
    DF_b: int, A_b: Fraction,
    DF_o: int, A_o: Fraction,
    win: dict,
    D0_int: int,
    alpha0_frac: Fraction,
    g_prop_frac: Fraction,
    z0_frac: Fraction,
    z1_frac: Fraction,
    kz_frac: Fraction,
    X_exp_frac: Fraction,
    d0_init_frac: Fraction,
    target_E_1step: int,
    expected_C_acc: int,
    expected_C_ord: int,
    R_prop_steps: int = 160,
    J_term_offset: int = 1800,
    reserve_A3_frac: Fraction = Fraction(1, 50),
    assert_B_lt_122: bool = False,
) -> dict:
    """
    Parametric top-level certifier for the full composed Section 4-8 architecture,
    incorporating ALL 5 Module 4 audited fixes (Fixes 4.1, 4.2, 4.3, 4.4, 4.5)
    plus explicit M_max = 2*H0 side-condition assertions.
    """
    q_sel = win["q"]
    y_sel = win["y_star"]
    M0_base = win["M0_lo"]
    rho_q_ub = win["rho_ub"]
    w_frac = win["width"]

    # 1. Block 0 (1-Block Fixed-Length Skip Start, j_0 = 1) + W_{<=q} Conditioning
    assert D0_int >= 134 + q_sel
    z0_iv = Iv.from_frac(z0_frac)
    d0_rem = D0_int - q_sel
    x0_req = (z0_iv + (z0_iv.sq() + Iv.from_int(4 * d0_rem) * z0_iv).sqrt()).ceil_hi_int()
    Delta_0 = x0_req + 78 * q_sel
    trunc_loss = Iv.from_int((3 ** q_sel) * q_sel) / Iv.pow2(80)
    dev0_loss = Iv.from_frac(rho_q_ub) * iv_exact_tilt_deficit(d0_rem, x0_req + 1)
    M0_eff_lo = (Iv.from_frac(M0_base) - trunc_loss - dev0_loss).lo_iv()
    assert M0_eff_lo.gt(Iv.from_int(0))

    delta_1 = (D0_int * alpha0_frac.numerator) // alpha0_frac.denominator
    assert delta_1 >= N0_MIN
    d0 = D0_int + delta_1

    # Direct global Block-0 checks (W2-AUDIT-A6 Fix 3)
    assert Delta_0 + delta_1 + 1 - LOG2_43_LO * D0_int < -10000
    assert 2 * delta_1 + Delta_0 + 2 < LOG2_43_LO * D0_int

    # Headline 1-step check: 4 + (317/200) * d0 < 2^{target_E_1step}
    assert 4 * 200 + 317 * d0 < 200 * (1 << target_E_1step)

    # 2. Phase 2 Propagation (r = 0..R_prop_steps - 1) with CumDeg + L^2 Pythagorean Chain
    deltas_prop = [delta_1]
    for _ in range(R_prop_steps + 1):
        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)

    w_half_iv = Iv.from_frac(w_frac / 2) + Iv.pow2(-999)
    D_cur = D0_int
    Delta_S = Delta_0
    alphas: list[Iv] = []
    betas: list[Iv] = []
    H0_up: Iv | None = None

    for r in range(R_prop_steps):
        d_r = deltas_prop[r]
        d_next = deltas_prop[r + 1]
        Q_r = d_r + d_next
        # Lemma 16.3 condition (< -1001, matching Audit Fix 4.4 / D3)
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

        alpha_r = (H_r_up.sqrt() * M_ret_up).hi_iv()
        beta_r = (H_r_up * M_rest_up + w_half_iv * def_sum_up).hi_iv()
        alphas.append(alpha_r)
        betas.append(beta_r)

        D_cur += d_r
        Delta_S += u_r

    assert H0_up is not None

    # 3. Phase 3 Infinite Geometric Tail (j >= J1, g_term = 101/100) WITH FIX 4.1!
    J1 = 1 + R_prop_steps
    d_J1 = deltas_prop[R_prop_steps]
    D_J1 = D_cur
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
    s2_c_p3 = Iv.from_int(0)
    C_rest_p3 = Iv.from_int(0)
    C_c_p3 = Iv.from_frac(Fraction(1935, 1000))  # valid since d_J1 > 2^88 >> 2^63
    c0_iv = Iv.from_frac(c0_OFF)
    neg_lc_knots: list[int] = []

    for i in range(len(P3_TAUS) - 1):
        t0_iv = Iv.from_frac(P3_TAUS[i])
        t1_iv = Iv.from_frac(P3_TAUS[i + 1])
        h_over_d_hi = (
            (Iv.from_int(128) * t1_iv * iv_ln(t1_iv * d_J1_iv) / d_J1_iv).sqrt()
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
            (
                Iv.from_int(2) * PI_IV * (t1_iv * Iv.from_frac(LOG2_3_HI) + Iv.from_int(41) / d_J1_iv)
            ).sqrt()
            + Iv.from_int(2).sqrt() / d_J1_iv.sqrt()
        ).sqrt().hi_iv()

        # FIX 4.1 (W2_audit_comp1.md): Clamp negative numerator to max(0, num_lc) BEFORE
        # dividing by log(d_J1), so 2*C_c + num_lc_pos/log(d_J1) is 100% sound as d_j -> inf!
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

    assert neg_lc_knots == [0, 1, 2, 3, 4, 5, 6, 7], f"Unexpected Fix 4.1 clamped knots: {neg_lc_knots}"
    C_ret_p3 = s2_c_p3.sqrt().hi_iv()
    alpha_J1_base = (
        C_H_p3.sqrt()
        * C_ret_p3
        * iv_pow_frac(d_J1_iv, Fraction(1, 2) - A_b)
        * iv_pow_frac(log_dJ1_iv, Fraction(3, 4))
    ).hi_iv()
    assert ((Iv.from_int(4) * d_J1_iv * log_dJ1_iv).sqrt() / d_J1_iv).lt(
        Iv.from_frac(Fraction(1, 10 ** 10))
    )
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
    a0_iv = alphas[0]
    b0_iv = betas[0]
    d0_init_iv = Iv.from_frac(d0_init_frac)
    lw_iv = a0_iv.sq() / (Iv.from_int(4) * d0_init_iv.sq())
    # Explicit M_max = 2*H0 side-condition assertion (W2_audit_comp1.md Section 4.6)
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
        ar = alphas[r]
        br = betas[r]
        rhs = ar * (c_cur + d_prev) + br
        disc = c_cur.sq() - rhs
        assert disc.gt(Iv.from_int(0)), f"ODE failed at r={r}"
        dr_iv = c_cur - disc.sqrt()
        assert dr_iv.ge_iv(ar / Iv.from_int(2))
        dr_up = dr_iv.hi_iv()
        c_cur = (c_cur - dr_up).lo_iv()
        d_prev = dr_up
        assert c_cur.gt(Iv.from_frac(Fraction(2, 1000)))

    # Phase 3 ODE tail induction (W2-AUDIT-A6 Fix 6)
    c_half = (c_cur / Iv.from_int(2)).lo_iv()
    c_half_10 = (c_half / Iv.from_int(10)).lo_iv()
    assert d_prev.le_iv(c_half_10)
    delta_J1_ub = (Iv.from_frac(Fraction(3, 5)) * alpha_J1_base + beta_J1_base / c_half).hi_iv()
    assert delta_J1_ub.le_iv(c_half_10)
    assert (Iv.from_frac(Fraction(18, 25)) * alpha_J1_base).le_iv(c_half_10)
    assert (Iv.from_int(2) * beta_J1_base).le_iv(c_half.sq())
    total_tail_drop = (
        Iv.from_frac(Fraction(3, 5)) * alpha_tail_sum + beta_tail_sum / c_half
    ).hi_iv()
    c_final = (c_cur - total_tail_drop).lo_iv()
    assert c_final.ge_iv(c_half)
    Z_final_lo = c_final.sq().lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-20))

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

    # FIX 4.2 (Prop. 6.9 Reachability B): Include +r_{d_Jc} <= (23/100)*d_Jc for X^{hi}!
    B_exp_true = (
        Iv.from_int(D_Jc + d_Jc) * Iv.from_frac(LOG2_43_HI)
        + Iv.from_frac(Fraction(23, 100)) * d_Jc_iv
        + Delta_S_Jc_up
        + Iv.from_int(20)
    ).hi_iv()
    log2_B_true = iv_log2(B_exp_true)
    B_bits = log2_B_true.ceil_hi_int()
    assert B_bits < d0
    if assert_B_lt_122:
        assert log2_B_true.lt(Iv.from_int(122))
        assert B_bits == 122

    # FIX 4.3 (Lemma 6.8): Include +Delta_Jc AND assert monotonicity for ALL j >= Jc!
    ov_ratio_Jc = ((Delta_Jc_up + Iv.from_int(2) * Delta_S_Jc_up + Iv.from_int(10)) / d_Jc_iv).hi_iv()
    assert ov_ratio_Jc.lt(Iv.from_frac(Fraction(1, 10 ** 10)))
    assert ov_ratio_Jc.lt(Iv.from_frac(Fraction(37, 1000)))
    assert d_Jc > 1000  # guarantees sqrt(log d / d) and 10/d strictly decrease for all j >= Jc!

    # FIX 4.4 (Prop. 6.11 + D3):
    #   (a) Lemma 16.3 at Q_term = (13/5)*d_j (< -1001 at Jc AND ratio bound for all j >= Jc)
    assert Fraction(13, 5) * d_Jc * LOG2_3_HI + Delta_S_Jc_up.ceil_hi_int() - LOG2_43_LO * D_Jc < -1001
    eps_p12 = Fraction(d_J1, D_Jc)
    assert eps_p12 < Fraction(1, 1 << 25)
    dj_over_Dj_hi = Fraction(1, 100) + eps_p12 + Fraction(Jc, D_Jc)
    assert dj_over_Dj_hi < Fraction(10001, 1000000)
    assert Fraction(13, 5) * dj_over_Dj_hi * LOG2_3_HI < LOG2_43_LO / 2  # all j >= Jc!
    #   (b) 3^{k_j} / X < 2^{-60000} for all j >= Jc (Module 6 E2 census!)
    assert d_Jc * LOG2_3_HI + 60000 + Delta_S_Jc_up.ceil_hi_int() + 4 < LOG2_43_LO * D_Jc
    #   (c) T_j strictly decreasing for all j >= Jc: log(d_Jc) > 3 / (2 * (a_o - 1/2))
    a_o_frac = A_o - Fraction(1, 4)
    a_o_iv = Iv.from_frac(a_o_frac)
    assert log_dJc_iv.gt(Iv.from_int(3) / (Iv.from_int(2) * (a_o_iv - Iv.from_frac(Fraction(1, 2)))))
    #   (d) Terminal error T_Jc (clean: dead variable mask_def_up removed)
    BF_o_iv = iv_pow_frac(Iv.from_int(15 * DF_o) / Iv.from_int(2), A_o)
    Mo_Jc_up = (
        Iv.from_int(18)
        * BF_o_iv
        * iv_pow_frac(d_Jc_iv, -a_o_frac)
        * (Iv.from_int(9) * log_dJc_iv + Iv.from_int(7))
        + Iv.from_int(92) * iv_pow_int(d_Jc_iv, -2)
    ).hi_iv()
    H_Jc_up = (C_H_p3 * (d_Jc_iv * log_dJc_iv).sqrt()).hi_iv()
    cap_term_up = (H_Jc_up / (Iv.pow2(300) * d_Jc_iv)).hi_iv()
    mask_fc_up = (H_Jc_up * (Iv.from_int(1) + Iv.pow2(116)) * iv_pow_int(d_Jc_iv, -6)).hi_iv()
    T_Jc_up = (H_Jc_up * Iv.from_int(2) * Mo_Jc_up + mask_fc_up + cap_term_up).hi_iv()
    assert T_Jc_up.lt(Z_final_lo / Iv.from_int(100))
    assert T_Jc_up.lt(Iv.pow2(-29))

    # FIX 4.5 (E1 Sublinear Step Constants C_acc, C_ord + Explicit Delta_S*ln2/D_Jc + State Floor):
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
    # Exact rigorous upper bound on M(d_j) / sqrt(d_j * log d_j) for all j >= Jc
    M_coeff_true = (
        (Iv.from_int(27) * (Iv.from_int(1) + Iv.from_int(1) / log2_d_Jc_lo) / LN2_IV).sqrt()
        + Iv.from_int(1) / (d_Jc_iv * log_dJc_iv).sqrt()
    ).hi_iv()
    C_width_Dj = ((C_Delta_tot + M_coeff_true) * Iv.from_frac(dj_over_Dj_hi).sqrt()).hi_iv()
    C_acc_up = ((LN2_IV / LN43_IV) * C_width_Dj * (log_D_ratio / c_src_lo).sqrt()).hi_iv()
    C_ord_up = ((Iv.from_int(1) + LN3_IV / LN2_IV) * C_acc_up).hi_iv()
    C_acc_int = C_acc_up.ceil_hi_int()
    C_ord_int = C_ord_up.ceil_hi_int()
    assert C_acc_int == expected_C_acc, f"{name}: C_acc={C_acc_int} != {expected_C_acc}"
    assert C_ord_int == expected_C_ord, f"{name}: C_ord={C_ord_int} != {expected_C_ord}"

    # Intermediate state floor x_k >= 2^{0.28 D_r} >> 2^{39705} for all blocks 0..j (given t_1 >= 16^{D_0}*t)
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
    log2_1step_iv = iv_log2(Iv.from_frac(Fraction(4, 1) + Fraction(317 * d0, 200)))
    assert log2_1step_iv.lt(Iv.from_int(target_E_1step))

    sum_alpha = Iv.from_int(0)
    sum_beta = Iv.from_int(0)
    for a_v, b_v in zip(alphas, betas):
        sum_alpha = sum_alpha + a_v
        sum_beta = sum_beta + b_v

    return {
        "name": name,
        "D0": str(D0_int),
        "D0_int": D0_int,
        "delta_1": str(delta_1),
        "d0": str(d0),
        "d0_int": d0,
        "q_sel": q_sel,
        "y_sel": y_sel,
        "log2_d0_enclosure": [fmt_iv_lo(log2_d0_iv, 6), fmt_iv_hi(log2_d0_iv, 6)],
        "log2_1step_enclosure": [fmt_iv_lo(log2_1step_iv, 6), fmt_iv_hi(log2_1step_iv, 6)],
        "E_1step": target_E_1step,
        "M0_eff_lo": fmt_iv_lo(M0_eff_lo, 7),
        "H0_up_iv": H0_up,
        "H0_ub": fmt_iv_sci_hi(H0_up, 6),
        "eps_A3_lo_iv": eps_A3_lo,
        "eps_A3_lo": fmt_iv_sci_lo(eps_A3_lo, 6),
        "sum_alpha_ub": fmt_iv_hi(sum_alpha, 6),
        "sum_beta_ub": fmt_iv_sci_hi(sum_beta, 5),
        "fix_4_1_neg_lc_knots_clamped": neg_lc_knots,
        "alpha_tail_ub": fmt_iv_sci_hi(alpha_tail_sum, 5),
        "beta_tail_ub": fmt_iv_sci_hi(beta_tail_sum, 5),
        "c_final_lo": fmt_iv_lo(c_final, 6),
        "Z_final_lo_iv": Z_final_lo,
        "Z_final_lo": fmt_iv_lo(Z_final_lo, 9),
        "Jc": Jc,
        "log2_d_Jc_enclosure": [fmt_iv_lo(log2_dJc_iv, 4), fmt_iv_hi(log2_dJc_iv, 4)],
        "fix_4_2_log2_B_true_ub": fmt_iv_hi(log2_B_true, 6),
        "B_bits": B_bits,
        "fix_4_3_lemma_6_8_ratio_ub": fmt_iv_sci_hi(ov_ratio_Jc, 4),
        "fix_4_3_monotone_all_j_ge_Jc": True,
        "fix_4_4_Q_term_lemma_16_3_verified": True,
        "fix_4_4_3kj_over_X_lt_2_neg60000": True,
        "fix_4_4_T_Jc_ub": fmt_iv_sci_hi(T_Jc_up, 4),
        "fix_4_4_T_j_monotone_all_j_ge_Jc": True,
        "fix_4_5_Delta_S_ln2_over_DJc_ub": fmt_iv_sci_hi(Delta_S_frac_iv, 4),
        "fix_4_5_M_coeff_true_ub": fmt_iv_hi(M_coeff_true, 6),
        "fix_4_5_C_acc_ub": fmt_iv_hi(C_acc_up, 4),
        "C_acc": C_acc_int,
        "fix_4_5_C_ord_ub": fmt_iv_hi(C_ord_up, 4),
        "C_ord": C_ord_int,
        "fix_4_5_state_floor_verified": True,
        "prop_7_1_linear_excess_ub": fmt_iv_sci_hi(lin_exc_Jc_up, 4),
        "lin_exc_Jc_up_iv": lin_exc_Jc_up,
    }


def _strip_iv_fields(rec: dict) -> dict:
    """Return JSON-serializable copy omitting internal Iv/int helper keys."""
    skip = {"D0_int", "d0_int", "H0_up_iv", "eps_A3_lo_iv", "Z_final_lo_iv", "lin_exc_Jc_up_iv"}
    return {k: v for k, v in rec.items() if k not in skip}


# ==============================================================================
# MODULE 5: ALL FOUR SEED TIERS CERTIFIED AT HEADLINE d_0 (FIXES 5.1 & 5.2)
# ==============================================================================

def certify_seed_tier0_1step(D0_int: int, d0: int, target_E: int = 68) -> dict:
    """
    Fix 5.2 (W2_audit_comp1.md): Tier 0 (1-step seed, Lau Prop. 7.3) with explicitly
    shifted starting halving exponent a_circ in {4*D0 + 2, 4*D0 + 3} (choosing the
    unique residue with 2^{a_circ} * t == 1 (mod 3)).
    Guarantees:
      - t_1 = (2^{a_circ}*t - 1)/3 > 16^{D0} * t >= 2^{2*D0} (for all t >= 1)
      - E1 Condition (S): a >= 4*D0 + 2 > 10 > 3.482
      - a <= 4*D0 + 3 + 4*3^{d0} < 5*3^{d0} (since 4*D0 + 3 < 3^{100} << 3^{d0})
      - 4 + (317/200)*d0 < 2^{target_E} -> D_A = 2^{2^{2^{target_E}}}!
    """
    assert D0_int > 60
    # Exact check that (2^{4*D0+2}*t - 1) > 3 * 2^{4*D0}*t <=> 2^{4*D0}*t > 1 (true for D0>=1, t>=1)
    assert 4 * D0_int + 3 < (3 ** 100) and 100 < d0
    assert 4 * 200 + 317 * d0 < 200 * (1 << target_E)
    l2_1step = iv_log2(Iv.from_frac(Fraction(4, 1) + Fraction(317 * d0, 200)))
    assert l2_1step.lt(Iv.from_int(target_E))
    return {
        "tier": 0,
        "name": "1-Step Seed (Lau Prop. 7.3 with Fix 5.2 shifted a_circ)",
        "a_circ_set": "{4*D0 + 2, 4*D0 + 3}",
        "t1_gt_16_pow_D0_t": True,
        "E1_condition_S_verified": True,
        "a_lt_5_times_3_pow_d0": True,
        "log2_1step_enclosure": [fmt_iv_lo(l2_1step, 6), fmt_iv_hi(l2_1step, 6)],
        "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E,
        "D_A": f"2^(2^(2^{target_E}))",
    }


def _a1_exact_saving_interval(L_d: int, R_d: int, ell: int, d: int, p: int) -> Fraction:
    """
    100% exact Fraction lower bound on A1 saving s_d across ALL m in [L_d, R_d],
    including ALL 4 exponents (e0, e1, e3, e4) from A1_multistep_3adic.md eq. (5.3).
    """
    assert L_d <= R_d
    if d == 1:
        assert R_d <= 2 * ell + 1
        return Fraction(ell) - Fraction(R_d, 2) - frac_log3_hi_frac(Fraction(R_d, 2))
    q = d - 1
    s_max_p1 = (R_d + d) // (d + 1)
    s_min_p1 = (L_d + d) // (d + 1)
    y_min = ell + 1 - s_max_p1
    y_max = ell + 1 - s_min_p1
    assert y_min >= 1, f"y_min={y_min} at d={d}"
    q_min = L_d // (d + 1) - d
    q_max = R_d // (d + 1)
    assert q_min >= 1, f"q_min={q_min} at d={d}"
    if q == 1:
        logQ_p1_hi = Fraction(q_max) * LN3_HI + 1
        pen = frac_log3_hi_frac(logQ_p1_hi)
        exps = [
            Fraction(q_min),
            Fraction(y_min) - pen,
            Fraction(2 * y_min - q_max) - pen,
            Fraction(y_min),
        ]
        return Fraction(1, 2) * (min(exps) - 3 * LOG3_2_HI)
    assert 2 <= p <= q
    logH_hi = Fraction(q * y_max) * LN3_HI
    r = q ** p
    rankin_base = E_HI * (1 + logH_hi / r)
    div_pen = Fraction(r, p) * frac_log3_hi_frac(rankin_base) + frac_log3_hi(p)
    e0 = Fraction(y_min) - frac_log3_hi(q)
    e1 = Fraction(q_min * (p - 1), p) - div_pen
    e3 = Fraction(y_min) - Fraction(q_max, p) - div_pen
    e4 = Fraction(y_min * (p + q * (p - 1)), p) - Fraction(q_max) - div_pen
    min_all = min(e0, e1, e3, e4)
    return min_all / (1 << q) - LOG3_2_HI * (1 + Fraction(1, 1 << q))


def certify_seed_tier1_A1(
    D0_int: int, d0: int, D_step: int, p_cap: int, m_a1: int, ell_a1: int, target_E: int
) -> dict:
    """
    Fix 5.1 (W2_audit_comp1.md): Full exact Fraction loop over ALL D_step = 51
    intervals d = 1..51 covering EVERY integer m in [ell_a1 + 2, d0 + m_a1],
    checking ALL 4 exponents (e0, e1, e3, e4) at every interval, asserting
    failed_count == 0, m*(s_min - 1) > d0 + 20, t_1 > 16^{D0}*t, and E1 Condition (S).
    """
    N_a1 = d0 + m_a1
    assert D_step == 51 and p_cap == 9 and m_a1 >= 1 and ell_a1 >= 1000
    cur_L = ell_a1 + 2
    savings: list[tuple[int, int, Fraction]] = []
    failed_count = 0

    for d_i in range(1, D_step + 1):
        if d_i == 1:
            p_d, R_d = 1, (18 * ell_a1) // 10
        elif d_i == 2:
            p_d, R_d = 1, (195 * ell_a1) // 100
        else:
            p_d = min(d_i - 1, p_cap)
            R_d = (
                ((d_i + 1) * ell_a1 * 1000 * p_d) // (1012 * p_d + 1000)
                if d_i < D_step
                else N_a1
            )
        R_d = min(R_d, N_a1)
        assert cur_L <= R_d, f"A1 interval gap at d={d_i}"
        sd_val = _a1_exact_saving_interval(cur_L, R_d, ell_a1, d_i, p_d)
        savings.append((d_i, p_d, sd_val))
        if sd_val <= 1:
            failed_count += 1
        cur_L = R_d + 1

    assert cur_L == N_a1 + 1, "A1 intervals failed to partition [ell+2, d0+m]"
    assert failed_count == 0, f"A1 had {failed_count} failed intervals!"
    worst_d, worst_p, s_min = min(savings, key=lambda x: x[2])
    assert worst_d == 51 and worst_p == 9
    assert Fraction(m_a1) * (s_min - 1) > Fraction(d0) + 20
    ratio_main = Fraction(m_a1) * (s_min - 1) / Fraction(d0)
    assert ratio_main > 1

    # Verify t_1 > 16^{D0} * t and E1 Condition (S): A_seed >= 2*(m_a1 - 1)*3^{ell_a1} >> max(4*D0, 3*m_a1)
    assert ell_a1 > 1000 and (m_a1 - 1) * (3 ** 100) > max(4 * D0_int, 3 * m_a1)

    l2l2_hi = (
        Iv.from_int(ell_a1) * Iv.from_frac(LOG2_3_HI)
        + iv_log2(Iv.from_int(6 * (m_a1 + 2)))
        + Iv.from_int(2)
    ).hi_iv()
    l23_hi = iv_log2(l2l2_hi).hi_iv()
    assert l2l2_hi.lt(Iv.pow2(target_E))
    assert l23_hi.lt(Iv.from_int(target_E))

    return {
        "tier": 1,
        "name": "A1 Elementary Weyl + Holder + Rankin (ZERO VMVT, Fix 5.1 all 51 intervals)",
        "D_step": D_step,
        "p_cap": p_cap,
        "m_a1": str(m_a1),
        "ell_a1": str(ell_a1),
        "intervals_checked": len(savings),
        "full_partition_verified": True,
        "failed_count": failed_count,
        "worst_interval_d": worst_d,
        "worst_interval_p": worst_p,
        "s_min_lo": fmt_dec_frac(s_min, 5, round_up=False),
        "m_times_s_min_minus_1_over_d0_lo": fmt_dec_frac(ratio_main, 5, round_up=False),
        "t1_gt_16_pow_D0_t": True,
        "E1_condition_S_verified": True,
        "log2_3_DA_ub": fmt_iv_hi(l23_hi, 6),
        "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E,
        "D_A": f"2^(2^(2^{target_E}))",
    }


def certify_seed_tier2_A4(D0_int: int, d0: int, d_max: int, L: int, k: int, target_E: int) -> dict:
    """
    100% pure outward-rounded Iv verification of A4 Theorem 5.3 (Self-Contained
    Karatsuba p-adic VMVT, Bertrand-only) hitting any prescribed good residue y_0 in G_{d0}.
    """
    D = d0 + k
    assert k * L - D + 1 >= 2 and L >= 10 ** 14
    # Verify t_1 > 16^{D0}*t and E1 Condition (S)
    assert L > 1000 and (k - 1) * (3 ** 100) > max(4 * D0_int, 3 * k)

    u_R1 = (9 * L) // 5
    u_R2 = 25 * L
    assert u_R1 < u_R2 < D
    d_at_D = (3 * D + 2 * L - 1) // (2 * L)
    assert d_at_D <= d_max
    d_min_R3 = 38
    assert (3 * (u_R2 + 1) + 2 * L - 1) // (2 * L) == d_min_R3
    m_min, m_max = d_min_R3 - 1, d_max - 1
    Delta_target = Iv.from_frac(Fraction(5, 100))
    t0_mult = 8

    # Regime 3 uniform bounds
    L_minus_r_R3_lo = L - (2 * L) // 3
    qd_R3_lo = (50 * L) // 79 - d_max
    qd_R3_hi = (2 * L) // 3 + 2
    assert qd_R3_lo > L_minus_r_R3_lo
    dm_iv = Iv.from_int(d_max)
    log3_dmax_fac_hi = (
        (dm_iv * iv_ln(dm_iv) - dm_iv + iv_ln(dm_iv) + Iv.from_int(2)) / LN3_IV
    ).hi_iv()
    assert Iv.from_int((d_min_R3 - 1) * L_minus_r_R3_lo).gt(
        Iv.from_int(qd_R3_hi) + log3_dmax_fac_hi
    )

    t0_min = (t0_mult // 2) * m_min * (m_min + 1) + 2 * m_min + 2
    E0_min = 2 * t0_min - (m_min * (m_min + 1)) // 2 - 2 * m_min
    assert -120 * (m_min ** 2) + 16 * m_min + 40 < 0
    alpha_hi = (Iv.from_int(2 * t0_min) / Iv.from_int(E0_min)).hi_iv()

    t0_max = (t0_mult // 2) * m_max * (m_max + 1) + 2 * m_max + 2
    val_for_r = Iv.from_int(m_max * (m_max + 1)) / (Iv.from_int(2) * Delta_target)
    r_iter_max = (Iv.from_int(m_max) * iv_ln(val_for_r)).ceil_hi_int()
    t_max = t0_max + m_max * r_iter_max
    assert (
        Iv.from_int(m_max * (m_max + 1)) / Iv.from_int(2)
        * iv_exp(-Iv.from_int(r_iter_max) / Iv.from_int(m_max))
    ).le_iv(Delta_target)

    val_r_min = Iv.from_int(m_min * (m_min + 1)) / (Iv.from_int(2) * Delta_target)
    r_iter_min = (Iv.from_int(m_min) * iv_ln(val_r_min)).ceil_hi_int()
    t_min = t0_min + m_min * r_iter_min
    assert iv_exp(Iv.from_int(4 * t_min) / Iv.from_int((4 * m_min) ** (m_min - 1))).lt(
        Iv.from_frac(Fraction(10001, 10000))
    )

    c_den = Iv.from_int(t0_mult // 2) + iv_ln(Iv.from_int(1) / (Iv.from_int(2) * Delta_target))
    assert ((Iv.from_int(2) * LN2_IV / LN3_IV) / c_den).lt(
        alpha_hi / (Iv.from_int(2) * LN3_IV)
    )
    log3_pmin_hi = (Iv.from_int(2) * LN2_IV + alpha_hi * iv_ln(Iv.from_int(m_max))) / LN3_IV
    den_max_lo = c_den + Iv.from_int(2) * iv_ln(Iv.from_int(m_max))
    A_coeff_hi = (Iv.from_int(m_max + 1) * log3_pmin_hi / (Iv.from_int(4) * den_max_lo)).hi_iv()
    R_ratio_hi = (
        Iv.from_frac(Fraction(m_min, m_min - 1)) * iv_ln(val_for_r)
        + Iv.from_frac(Fraction(1, m_min - 1))
    ).hi_iv()

    r_over_m_hi = (iv_ln(val_for_r) + Iv.from_frac(Fraction(1, m_min))).hi_iv()
    frac_r_2t_hi = (
        Iv.from_int(1)
        / (Iv.from_int(2) * (Iv.from_int(1) + Iv.from_int(t0_mult // 2) / r_over_m_hi))
    ).hi_iv()
    step_over_m_hi = (
        (iv_ln(Iv.from_int(5)) / LN3_IV) / Iv.from_int(m_min)
        + (
            Iv.from_int(2) * iv_ln(Iv.from_int(t_max))
            - iv_ln(Iv.from_int(m_max))
            + Iv.from_int(1)
            + Iv.from_int(m_max) * LN2_IV
        ) / LN3_IV
    ).hi_iv()
    B_coeff_hi = (frac_r_2t_hi * step_over_m_hi).hi_iv()
    AR_iv = A_coeff_hi * R_ratio_hi
    assert AR_iv.gt(B_coeff_hi)
    sub_lo = ((B_coeff_hi / R_ratio_hi) * (Iv.from_int(1) + iv_ln(AR_iv / B_coeff_hi))).lo_iv()
    log3_C_per_2t_hi = (A_coeff_hi + B_coeff_hi - sub_lo).hi_iv()

    ln_2N_hi = LN2_IV + Iv.from_int(L) * LN3_IV
    extra_2t_hi = Iv.from_frac(Fraction(2, 10))
    assert (
        (
            (Iv.from_frac(Fraction(d_min_R3 * (d_min_R3 + 1), 2)) + Delta_target) * LN2_IV
            + iv_ln(Iv.from_int(12 * d_min_R3))
        )
        / (LN3_IV * Iv.from_int(2 * t0_min))
    ).lt(extra_2t_hi)
    log3_pref_R3_hi = (
        Iv.from_int(2) * iv_ln(Iv.from_int(2) + ln_2N_hi) / LN3_IV
        + iv_ln(Iv.from_int(1 + 2 * d_max)) / LN3_IV
        + LN2_IV / LN3_IV
        + extra_2t_hi
        + log3_C_per_2t_hi
    ).hi_iv()
    sav_R3_lo = (
        (Iv.from_int(1) - Delta_target) * Iv.from_int(L_minus_r_R3_lo) / Iv.from_int(2 * t_max)
        - log3_pref_R3_hi
    ).lo_iv()
    assert sav_R3_lo.gt(Iv.from_int(0))

    # Regime 1
    r1_hi = (u_R1 + 1) // 2 - 1
    sav_R1_lo = (
        Iv.from_int(L - r1_hi)
        - iv_ln(Iv.from_int(3) * (Iv.from_int(1) + Iv.from_int(L) * LN3_IV)) / LN3_IV
    ).lo_iv()
    assert sav_R1_lo.gt(Iv.from_int(0))

    # Regime 2
    L_minus_r2_lo = L // 3
    qd_R2_lo = (38 * L) // 100 - 38
    A2_hi = Iv.from_int(19) + Iv.from_int(3) * (Iv.from_int(1) + Iv.from_int(L) * LN3_IV)
    l3_t1 = (iv_ln(A2_hi) / LN3_IV - Iv.from_int(L_minus_r2_lo)).hi_iv()
    l3_t2 = (Iv.from_int(37) * iv_ln(Iv.from_int(L)) / LN3_IV - Iv.from_int(qd_R2_lo)).hi_iv()
    l3_sum = (iv_max_hi(l3_t1, l3_t2) + LN2_IV / LN3_IV).hi_iv()
    assert l3_sum.lt(Iv.from_int(0))
    sav_R2_lo = (-l3_sum / Iv.pow2(37) - LN2_IV / LN3_IV).lo_iv()
    assert sav_R2_lo.gt(Iv.from_int(0))

    sav_unif_lo = iv_min_lo(sav_R1_lo, iv_min_lo(sav_R2_lo, sav_R3_lo))
    margin_a4 = (Iv.from_int(k - 2) * sav_unif_lo - Iv.from_int(D - L)).lo_iv()
    assert margin_a4.gt(Iv.from_int(1))

    l2l2_hi = (
        Iv.from_int(L) * Iv.from_frac(LOG2_3_HI) + iv_log2(Iv.from_int(6 * k)) + Iv.from_int(2)
    ).hi_iv()
    l23_hi = iv_log2(l2l2_hi).hi_iv()
    assert l2l2_hi.lt(Iv.pow2(target_E))
    assert l23_hi.lt(Iv.from_int(target_E))

    return {
        "tier": 2,
        "name": "A4 Self-Contained Karatsuba p-adic VMVT (Bertrand-only)",
        "d_max": d_max,
        "L": str(L),
        "k": str(k),
        "sav_R1_lo": fmt_iv_sci_lo(sav_R1_lo, 5),
        "sav_R2_lo": fmt_iv_lo(sav_R2_lo, 5),
        "sav_R3_lo": fmt_iv_lo(sav_R3_lo, 5),
        "sav_unif_lo": fmt_iv_lo(sav_unif_lo, 5),
        "t1_gt_16_pow_D0_t": True,
        "E1_condition_S_verified": True,
        "log2_3_DA_ub": fmt_iv_hi(l23_hi, 6),
        "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E,
        "D_A": f"2^(2^(2^{target_E}))",
    }


def certify_seed_tier3_A3(
    D0_int: int, d0: int, q_sel: int, H0_up: Iv, eps_A3_lo: Iv, L: int, k: int, target_E: int
) -> dict:
    """
    100% exact Fraction verification of A3 Theorem 3.4 (Double-Shift Korobov-Karatsuba VMVT)
    coupled directly to A6's signed Jensen functional Phi(y) on {y in G_{d0} : y == y_* (mod 3^{q_sel})}.
    Covers ALL 5 regimes (1, 2, 3, 3b, 4), explicitly asserting d_min_3b > 20, d_min_r4 > 20,
    t_1 > 16^{D0}*t, E1 Condition (S), and Prop. 7.4' -> D_A = 2^{2^{2^{target_E}}}.
    """
    assert L >= q_sel + 1 and k >= 3 and L < d0
    # Verify t_1 > 16^{D0}*t and E1 Condition (S)
    assert L > 1000 and (k - 1) * (3 ** 100) > max(4 * D0_int, 3 * k)

    r_main = ((L - 60) * 25) // 47
    r1_main = r_main + 1
    a_main = (L - r_main - 60) // 2
    assert r_main >= 1000 and a_main >= 1000 and (L - r_main) - 2 * a_main >= 60
    alpha_main = Fraction(a_main, r1_main)
    c_R = Fraction(133, 50)
    exp_neg_cR_hi = frac_exp_neg_hi(c_R, terms=35)

    # Regime 1: [L + 2, floor(1.98 * L)]
    m_reg1_max = (198 * L) // 100
    assert frac_log3_hi(m_reg1_max) < Fraction(L, 100) - 20

    # Regime 2: (1.98 * L, 3 * L] (d = 4, R = 20)
    r1_r2_lo = (198 * L) // 500
    r1_r2_hi = (3 * L + 4) // 5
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
        4 * frac_log3_hi(9 * s_r2)
        + (2 * eta_r2 + 1) * a_r2_hi
        + 2 * s_r2 * frac_log3_hi_frac(1 + PI_HI * d_r2)
        + 2 * log3_D_r2
    )
    assert Fraction(e4_lo - loss_r2, 2 * s_r2 * s_r2) > 40

    # Regime 3: (3 * L, 1000 * L] (exact check for EVERY integer d!)
    m_reg3_max = 1000 * L
    d_reg3_min = (3 * L + 1 + r_main) // r1_main - 1
    d_reg3_max = (m_reg3_max + r_main) // r1_main - 1
    assert d_reg3_min >= 5

    def exact_arith_lb(d_val: int) -> Fraction:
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
        j2 = max(
            j1 + 1,
            ((2 * d_val + 1) * r1_main + 2 * (a_main + r1_main) - 1) // (2 * (a_main + r1_main)),
        )
        s2 = Fraction(0)
        if j2 <= d_val:
            cnt2 = d_val - j2 + 1
            s2 = r1_main * (((d_val - j2) * (d_val - j2 + 1)) // 2) - Fraction(cnt2 * d_val, 2)
        return s1 + s2

    for d_val in range(d_reg3_min, d_reg3_max + 1):
        if d_val <= 20:
            R_val = 6 * d_val
            eta_hi = Fraction(d_val * (d_val - 1), 2) * (Fraction(d_val - 1, d_val) ** (R_val - 1))
        else:
            R_val = (c_R.numerator * d_val) // c_R.denominator + 2
            eta_hi = Fraction(d_val * (d_val - 1), 2) * exp_neg_cR_hi
        s_val = R_val * d_val
        if d_val <= 250:
            sav = Fraction(0)
            for j in range(1, d_val + 1):
                ej = min(
                    j * a_main,
                    (d_val - j) * r1_main,
                    2 * j * a_main - (d_val + 1 - j) * r1_main - Fraction(d_val, 2),
                )
                if ej > 0:
                    sav += ej
        else:
            sav = exact_arith_lb(d_val)
        log3_D = (
            Fraction(d_val * (d_val + 1), 2) * (frac_log3_hi(64) + 8 * d_val * frac_log3_hi(d_val))
            + R_val * (2 * d_val * frac_log3_hi(4 * R_val * d_val) + d_val * d_val * LOG3_2_HI)
        )
        loss = (
            d_val * frac_log3_hi(9 * s_val)
            + (2 * eta_hi + 1) * a_main
            + 2 * s_val * frac_log3_hi_frac(1 + PI_HI * d_val)
            + 2 * log3_D
        )
        assert Fraction(sav - loss, 2 * s_val * s_val) > 40, f"A3 Regime 3 failed at d={d_val}"

    # Regime 3b & Regime 4
    m_reg3b_max = min(50_000 * L, (d0 + k) // 4)
    assert m_reg3b_max > m_reg3_max and d0 + k > m_reg3b_max
    sv_main = (alpha_main * alpha_main) / ((alpha_main + 1) * (2 * alpha_main + 1))

    def universal_C_raw(d_lo: int, d_hi: int) -> Fraction:
        assert Fraction(r1_main) > frac_log3_hi(d_hi)
        c_R_eff = c_R * (1 + Fraction(2, c_R * d_lo))
        R_hi = (c_R.numerator * d_hi) // c_R.denominator + 2
        s_hi = R_hi * d_hi
        log3_D_over_d2_hi = (
            (frac_log3_hi(64) + 8 * d_hi * frac_log3_hi(d_hi))
            + c_R_eff * (2 * frac_log3_hi(4 * R_hi * d_hi) + d_hi * LOG3_2_HI)
        )
        minor = (
            Fraction(4, d_lo)
            + Fraction(1, r1_main)
            + frac_log3_hi(9 * s_hi) / (r1_main * d_lo)
            + Fraction(1, d_lo * d_lo)
            + (2 * c_R_eff * frac_log3_hi_frac(1 + PI_HI * d_hi)) / r1_main
            + (2 * log3_D_over_d2_hi) / r1_main
        )
        net = sv_main - alpha_main * exp_neg_cR_hi - minor
        assert net > 0
        return (net / (2 * c_R_eff * c_R_eff)) * (Fraction(r1_main, L) ** 3)

    d_min_3b = (m_reg3_max + 1 + r_main) // r1_main - 1
    d_max_3b = (m_reg3b_max + r_main) // r1_main - 1
    assert d_min_3b > 20  # W2_audit_comp1.md Section 4.6 explicit assertion!
    C_raw_3b = universal_C_raw(d_min_3b, d_max_3b)
    assert C_raw_3b * Fraction(L ** 3, m_reg3b_max ** 2) > 40

    d_min_r4 = (m_reg3b_max + 1 + r_main) // r1_main - 1
    d_max_r4 = (d0 + k + r_main) // r1_main - 1
    assert d_min_r4 > 20  # W2_audit_comp1.md Section 4.6 explicit assertion!
    C_raw = universal_C_raw(d_min_r4, d_max_r4)
    assert (10 ** 10) < (3 ** 25)
    C_cert = C_raw - Fraction(1, 10 ** 10) * Fraction((d0 + k) ** 2, L ** 3)
    assert C_cert > 0
    assert C_cert * Fraction(L ** 3, (d0 + 2) ** 2) < 10

    # Telescoping sum & A6 signed Jensen functional Phi(y) Fourier master check
    M_max_int = (Iv.from_int(2) * H0_up).ceil_hi_int()
    inv_half_eps = (Iv.from_int(2) / eps_A3_lo).ceil_hi_int()
    sum_beta_lo = C_cert * Fraction(L ** 3 * (k - 1), (d0 + 2) * (d0 + k + 1))
    req_sum_beta = (
        Fraction(k + q_sel - 1)
        + Fraction(d0 - q_sel - L, 2)
        + frac_log3_hi(inv_half_eps * M_max_int)
    )
    margin = sum_beta_lo - req_sum_beta
    assert margin > 0
    assert k * L - k - q_sel + 1 > frac_log3_hi(2 * inv_half_eps * M_max_int)

    # Prop. 7.4' & D_A bound
    v0 = 33089
    assert 212 + Fraction(25, 11) * (2 * v0 + 16 * k) < (1 << 200)
    log2_log2_DA_hi = (5 * k).bit_length() + L * LOG2_3_HI
    assert log2_log2_DA_hi < (1 << target_E)
    l23_hi = iv_log2(Iv.from_frac(log2_log2_DA_hi)).hi_iv()
    assert l23_hi.lt(Iv.from_int(target_E))

    return {
        "tier": 3,
        "name": "A3 Double-Shift Korobov-Karatsuba VMVT (coupled to A6 Phi(y) at q=13)",
        "q_sel": q_sel,
        "L": str(L),
        "k": str(k),
        "regime_3_d_range": [d_reg3_min, d_reg3_max],
        "d_min_3b": d_min_3b,
        "d_min_r4": d_min_r4,
        "C_cert_lo": fmt_dec_frac(C_cert, 7, round_up=False),
        "margin_lo": fmt_iv_sci_lo(Iv.from_frac(margin), 5),
        "t1_gt_16_pow_D0_t": True,
        "E1_condition_S_verified": True,
        "log2_3_DA_ub": fmt_iv_hi(l23_hi, 6),
        "E_target": target_E,
        "bits_saved_vs_lau": 163 - target_E,
        "D_A": f"2^(2^(2^{target_E}))",
    }


# ==============================================================================
# MODULE 6: E2 SHIFTED-CLOCK HYBRID CENSUS & UNIFORM-IN-t c*(t) (FIXES 6.1-6.3)
# ==============================================================================

def verify_module_6_E2_census(
    DF_b: int, A_b: Fraction, Z_final_lo: Iv, D0_int: int, L_a3: int
) -> dict:
    """
    100% pure outward-rounded Iv & exact Fraction verification of E2 Hybrid L^2/L^1
    Census WITH:
      - Fixes 6.1 & 6.2: Shifted clock N = ceil(m log2 3) + 1 (3^m * 2^{-N} <= 1/2),
        repairing BOTH Lemma 4.7' Abel sum (-43/100 slack) and Lemma 6.13' clipping
        (+21/20 slack, 3 -> 31/10 in Ch_hi and fA), certifying C0 = 36 Standalone
        (Z=29/1000), C0 = 84 Standalone (Z=2^{-29}), and C0 = 36 Composed!
      - Fix 6.3: Exact small-t crossover (t in [2, 3277]) and exact uniform-in-t
        density c*(t) = 1 / (t^2 * (1 + 2^{-C} * log t) * D_A) for C in [2, 2^{48}],
        strictly dominating Lau's t^{-25/11}/D_A for ALL t >= 2 with zero cost to D_A!
    """
    # 6A. Exact 80/63 lift sum & T_0 < 1733/1000
    lift_sums = {}
    for s_mod3 in (0, 1, 2):
        lift_sums[s_mod3] = (
            sum(Fraction(1, 4 ** r) for r in range(3) if (s_mod3 + r) % 3 != 0)
            / Fraction(63, 64)
        )
    assert max(lift_sums.values()) == Fraction(80, 63)
    T0_E2 = Fraction(1733, 1000)
    assert (Iv.from_frac(Fraction(5, 2)) * LN2_IV + Iv.pow2(-60000)).lt(Iv.from_frac(T0_E2))

    # 6B. Fixes 6.1 & 6.2: Exact shifted-clock Abel sum & Lemma 6.13' identities
    for jbar in (1, 10, 100):
        shifted_abel = Fraction(3, 2) + (C0_OFF / 2) * (jbar - 1)
        assert shifted_abel == (C0_OFF / 2) * (jbar + 1) - Fraction(43, 100)
        assert shifted_abel < (C0_OFF / 2) * (jbar + 1)
    assert c0_OFF - Fraction(1, 2) == Fraction(21, 20) > 0

    # Shifted-clock chain parameters (N = ceil(m log2 3) + 1 <= m*LOG2_3_HI + 2)
    c_step = Fraction(13, 12)
    c_ch = Fraction(1083, 1000)
    gamma = Fraction(3, 25)
    gamma_L = Fraction(1, 8)
    gamma_x = Fraction(1, 8)
    K_hoeff = 7200
    assert c_step - c_ch == Fraction(1, 3000)
    delta_lo = Fraction(1, 1) / c_step - LOG2_3_HI / 2 - gamma
    assert delta_lo > Fraction(1059, 100000)

    lam_std_iv = Iv.from_int(66176) * LN2_IV
    lam_std_lo = lam_std_iv.lo_iv()
    lam_std_hi = lam_std_iv.hi_iv()

    # Shifted-clock side conditions:
    # (1) h + 2 <= delta * n
    assert (
        (Iv.from_frac(LOG2_3_HI) / Iv.from_int(2 * K_hoeff)).sqrt()
        + Iv.from_int(4) / (Iv.from_int(K_hoeff) * lam_std_lo)
    ).lt(Iv.from_frac(delta_lo))
    assert (Iv.from_int(1) + Iv.from_frac(gamma_L) / lam_std_lo).lt(Iv.from_frac(c_ch))
    # (2) Regime 3a (m >= 26*L_0): k_+ <= m under N <= m*LOG2_3_HI + 2
    m_3a_min = Iv.from_int(26) * lam_std_lo
    assert (
        Iv.from_frac(LOG2_3_HI) / Iv.from_int(2)
        + ((Iv.from_frac(LOG2_3_HI) + Iv.from_int(2) / m_3a_min) / Iv.from_int(52)).sqrt()
        + Iv.from_int(4) / m_3a_min
    ).lt(Iv.from_int(1))
    # (3) 3 -> 31/10 shift justification: sqrt(2 / (K_hoeff * LOG2_3_HI)) < 0.05
    assert (Iv.from_int(2) / (Iv.from_int(K_hoeff) * Iv.from_frac(LOG2_3_HI))).sqrt().lt(
        Iv.from_frac(Fraction(5, 100))
    )

    theta_hi = iv_pow_frac(Iv.from_frac(c_ch), Fraction(1, 4) - A_b).hi_iv()
    assert theta_hi.lt(Iv.from_int(1))
    one = Iv.from_int(1)
    s0_hi = (one / (one - theta_hi)).hi_iv()
    s1_hi = (theta_hi / (one - theta_hi).sq()).hi_iv()
    s2_hi = (theta_hi * (one + theta_hi) / iv_pow_int(one - theta_hi, 3)).hi_iv()

    s2l3_hi = (Iv.from_int(2) * Iv.from_frac(LOG2_3_HI)).sqrt().hi_iv()
    c31 = Iv.from_frac(Fraction(31, 10))
    Ch_hi = (s2l3_hi + c31 / (Iv.from_int(K_hoeff).sqrt() * lam_std_lo)).sqrt().hi_iv()
    s_ab_hi = Iv.from_frac(C0_OFF / 2).sqrt().hi_iv()  # 100% VALID under shifted clock!
    dfg_hi = iv_pow_frac(Iv.from_int(DF_b) / Iv.from_frac(gamma), A_b).hi_iv()
    pref_psi_hi = (s_ab_hi * Ch_hi * dfg_hi).hi_iv()
    one_minus_egL_lo = (one - iv_exp(-Iv.from_frac(gamma_L))).lo_iv()
    one_minus_2gx_lo = (one - iv_pow_frac(Iv.from_int(2), -gamma_x)).lo_iv()
    lift_l2_hi = (
        Iv.from_frac(Fraction(80, 63) * Fraction(4, 3) * T0_E2)
    ).sqrt().hi_iv()

    def check_e2_repaired(
        label: str, Z_min_iv: Iv, lam_lo_v: Iv, lam_hi_v: Iv,
        K_bal_frac: Fraction, expected_C0: int, pure_reg2: bool = False
    ) -> dict:
        alpha_err = Iv.from_frac(Fraction(42, 100))
        f_small = Iv.from_frac(Fraction(1, 200))
        f4 = one - Iv.from_int(3) * f_small
        Phi_b = (alpha_err * Z_min_iv) / Iv.from_frac(Fraction(4, 3) * T0_E2)
        Z_star = ((one - alpha_err) * Z_min_iv).lo_iv()

        ln_L0 = iv_ln(Iv.from_int(2) / (f_small * Phi_b))
        ln_Lb = iv_ln(Iv.from_int(2) / (one_minus_egL_lo * f_small * Phi_b))
        cL0 = ln_L0.ceil_hi_int() + 1
        cLb = ln_Lb.ceil_hi_int() + 1
        assert Iv.from_int(cL0).gt(ln_L0)
        assert Iv.from_int(cLb).gt(ln_Lb)
        # Shifted-clock Lemma 6.13' hypothesis: U_0 / K_0 = C_off / (f4 * Phi_b) > 1 > 1/2!
        assert (Iv.from_frac(C0_OFF) / (f4 * Phi_b)).gt(one)

        Cx_hi = (Iv.from_frac(C0_OFF) / (one_minus_2gx_lo * f_small * Phi_b)).hi_iv()
        cJ_hi = (iv_log2(Cx_hi) + Iv.from_int(2)).hi_iv()

        eta0_hi = (one + Iv.from_int(cL0) / lam_lo_v).hi_iv()
        etab_hi = (one + Iv.from_int(cLb) / lam_lo_v).hi_iv()
        etaJ_hi = (INV_LN2_IV + cJ_hi / lam_lo_v).hi_iv()
        Lb_lo = (lam_lo_v + Iv.from_int(cLb)).lo_iv()
        br_hi = (
            s0_hi * etaJ_hi
            + s1_hi * Iv.from_frac(gamma_x) / lam_lo_v
            + (
                s1_hi * Iv.from_frac(gamma_L) * etaJ_hi
                + s2_hi * Iv.from_frac(gamma_x * gamma_L) / lam_lo_v
            ) / (Iv.from_int(4) * Lb_lo)
        ).hi_iv()

        c3b_1 = (Iv.from_frac(C0_OFF) * Iv.from_int(36) / Iv.from_frac(Fraction(63, 64))).hi_iv()
        c3b_2 = (
            Iv.from_frac(C0_OFF) * Iv.from_int(3) / Iv.from_frac(Fraction(63, 64))
            + Iv.from_int(128)
        ).hi_iv()
        fA_3b = (
            Iv.from_frac(Fraction(80, 63)) * (c3b_1 * eta0_hi + c3b_2 / lam_lo_v) / (f4 * Phi_b)
        ).hi_iv()

        if pure_reg2:
            eps_m2 = (one / (Iv.from_int(K_hoeff) * Lb_lo)).hi_iv()
            fA_r2 = (
                Iv.from_frac(Fraction(80, 63))
                * Iv.from_frac(C0_OFF)
                * (
                    s2l3_hi * ((one + eps_m2) * Iv.from_int(K_hoeff)).sqrt() * etab_hi.sqrt() * eta0_hi.sqrt()
                    + c31 / lam_lo_v
                )
                / (f4 * Phi_b)
            ).hi_iv()
            fB_r2 = (
                lift_l2_hi
                * pref_psi_hi
                * br_hi
                / (iv_pow_frac(Iv.from_int(K_hoeff), Fraction(29, 20)) * iv_pow_frac(lam_lo_v, Fraction(7, 10)))
            ).hi_iv()
            fAs, fBs = [fA_r2, fA_3b], [fB_r2, Iv.from_int(0)]
        else:
            Kb = Iv.from_frac(K_bal_frac)
            L_tr_lo = iv_pow_frac(Kb / Iv.from_int(K_hoeff), Fraction(17, 7)).lo_iv()
            lam_tr_lo = (L_tr_lo - Iv.from_int(cLb)).lo_iv()
            assert lam_tr_lo.gt(lam_hi_v)
            eps_m1 = (one / (Kb * iv_pow_frac(Lb_lo, Fraction(10, 17)))).hi_iv()
            fA_r1 = (
                Iv.from_frac(Fraction(80, 63))
                * Iv.from_frac(C0_OFF)
                * (
                    s2l3_hi
                    * ((one + eps_m1) * Kb).sqrt()
                    * iv_pow_frac(etab_hi, Fraction(5, 17))
                    * eta0_hi.sqrt()
                    / iv_pow_frac(lam_lo_v, Fraction(7, 34))
                    + c31 / lam_lo_v
                )
                / (f4 * Phi_b)
            ).hi_iv()
            fB_r1 = (
                lift_l2_hi
                * pref_psi_hi
                * br_hi
                / (iv_pow_frac(Kb, Fraction(29, 20)) * iv_pow_frac(lam_lo_v, Fraction(7, 68)))
            ).hi_iv()

            eta0_tr = (one + Iv.from_int(cL0) / lam_tr_lo).hi_iv()
            etab_tr = (one + Iv.from_int(cLb) / lam_tr_lo).hi_iv()
            etaJ_tr = (INV_LN2_IV + cJ_hi / lam_tr_lo).hi_iv()
            eps_m2 = (one / (Iv.from_int(K_hoeff) * L_tr_lo)).hi_iv()
            fA_r2 = (
                Iv.from_frac(Fraction(80, 63))
                * Iv.from_frac(C0_OFF)
                * (
                    s2l3_hi * ((one + eps_m2) * Iv.from_int(K_hoeff)).sqrt() * etab_tr.sqrt() * eta0_tr.sqrt()
                    + c31 / lam_tr_lo
                )
                / (f4 * Phi_b)
            ).hi_iv()
            br_tr = (
                s0_hi * etaJ_tr
                + s1_hi * Iv.from_frac(gamma_x) / lam_tr_lo
                + (
                    s1_hi * Iv.from_frac(gamma_L) * etaJ_tr
                    + s2_hi * Iv.from_frac(gamma_x * gamma_L) / lam_tr_lo
                ) / (Iv.from_int(4) * L_tr_lo)
            ).hi_iv()
            fB_r2 = (
                lift_l2_hi
                * pref_psi_hi
                * br_tr
                / (iv_pow_frac(Iv.from_int(K_hoeff), Fraction(29, 20)) * iv_pow_frac(lam_tr_lo, Fraction(7, 10)))
            ).hi_iv()
            fAs, fBs = [fA_r1, fA_r2, fA_3b], [fB_r1, fB_r2, Iv.from_int(0)]

        C0 = 120
        while C0 > 1:
            tc = Iv.pow2(-(C0 - 1))
            tsq = tc.sqrt()
            if all((fA * tc + fB * tsq).lt(Z_star) for fA, fB in zip(fAs, fBs)):
                C0 -= 1
            else:
                break
        assert C0 == expected_C0, f"{label}: got C0={C0}, expected {expected_C0}"
        tc_c = Iv.pow2(-C0)
        tsq_c = tc_c.sqrt()
        max_ratio_iv = Iv.from_int(0)
        for fA, fB in zip(fAs, fBs):
            rat = (fA * tc_c + fB * tsq_c) / Z_star
            assert rat.lt(one)
            max_ratio_iv = iv_max_hi(max_ratio_iv, rat)
        return {
            "label": label,
            "C0": C0,
            "max_ratio_ub": fmt_iv_hi(max_ratio_iv, 6),
            "lt_1": True,
        }

    res_std_29 = check_e2_repaired(
        "Standalone (t >= 16^16544, Z = 29/1000)",
        Iv.from_frac(Fraction(29, 1000)),
        lam_std_lo,
        lam_std_hi,
        Fraction(3 << 39, 1),
        expected_C0=36,
    )
    res_std_drop = check_e2_repaired(
        "Standalone (t >= 16^16544, Z = 2^-29)",
        Iv.pow2(-29),
        lam_std_lo,
        lam_std_hi,
        Fraction(3 << 39, 1),
        expected_C0=84,
    )
    Z_comp_lo = (Z_final_lo - Iv.pow2(-29)).lo_iv()
    lam_comp_iv = Iv.from_int(2 * D0_int) * LN2_IV
    res_comp = check_e2_repaired(
        "Composed (t_1 >= 2^(2 D_0), Z >= Z_final - 2^-29)",
        Z_comp_lo,
        lam_comp_iv.lo_iv(),
        lam_comp_iv.hi_iv(),
        Fraction(1, 1),
        expected_C0=36,
        pure_reg2=True,
    )
    res_comp["Z_comp_lo"] = fmt_iv_lo(Z_comp_lo, 9)
    assert res_comp["C0"] + 5 < 100

    # 6C. Fix 6.3: Exact small-t crossover (1 + log t vs t^{3/11}) & uniform-in-t c*(t)!
    bad_ts: list[int] = []
    exp_3_11 = Fraction(3, 11)
    for t_int in range(2, 3400):
        lhs_iv = one + iv_ln(Iv.from_int(t_int))
        rhs_iv = iv_pow_frac(Iv.from_int(t_int), exp_3_11)
        if lhs_iv.gt(rhs_iv):
            bad_ts.append(t_int)
        elif lhs_iv.lt(rhs_iv):
            pass
        else:
            raise AssertionError(f"Ambiguous crossover comparison at t={t_int}")
    assert bad_ts[0] == 2 and bad_ts[-1] == 3277 and len(bad_ts) == 3276
    bad_coprime3 = [t for t in bad_ts if t % 3 != 0]
    assert len(bad_coprime3) == 2184
    # Monotonicity for all t >= 118: (3/11)*t^{3/11} > 1 <=> 3^11 * 118^3 > 11^11
    assert (3 ** 11) * (118 ** 3) > (11 ** 11)

    # Uniform-in-t upgrade c*(t) = 1 / (t^2 * (1 + 2^{-C} * log t) * D_A) for C in [2, 2^{48}]:
    # 1) C >= 2 => 2^{-C} <= 1/4 < 3/11 => 1 + 2^{-C} log t < 1 + (3/11) log t < t^{3/11} for ALL t >= 2!
    assert Fraction(1, 4) < Fraction(3, 11)
    # 2) C <= 2^{48} => 2^C < S_seed * ln 2 (since L_a3 * log2(3) > 2^{48}), zero cost to D_A = 2^{2^{2^{50}}}!
    assert (1 << 48) < L_a3 * LOG2_3_LO

    return {
        "clock_formula": "N = ceil(m * log2(3)) + 1",
        "shifted_clock_3m_2negN_ub": "1/2",
        "fix_6_1_abel_sum_slack_exact": "-43/100",
        "fix_6_2_lemma_6_13_slack_exact": "21/20",
        "fix_6_2_Ch_fA_const": "31/10",
        "lift_sum_max_exact": "80/63",
        "T0_ub_exact": "1733/1000",
        "standalone_Z_29_1000": res_std_29,
        "standalone_Z_2_neg29": res_std_drop,
        "composed_Z_final": res_comp,
        "fix_6_3_small_t_crossover": {
            "t_min": bad_ts[0],
            "t_max": bad_ts[-1],
            "count_all_integers": len(bad_ts),
            "count_coprime_3": len(bad_coprime3),
            "monotone_for_t_ge": 118,
            "strict_reversal_for_t_ge": 3278,
        },
        "fix_6_3_uniform_density_c_star": {
            "formula": "1 / (t^2 * (1 + 2^(-C) * log(t)) * D_A)",
            "C_min": 2,
            "C_max_zero_cost": "2^48",
            "strictly_dominates_t_neg_25_11_for_all_t_ge_2": True,
            "equals_1_over_DA_at_t_1": True,
            "zero_cost_to_DA_2_2_2_50": True,
        },
    }


# ==============================================================================
# MASTER CERTIFICATE ASSEMBLY
# ==============================================================================

def certificate() -> dict:
    self_test_iv_engine()

    # Fourier profile log2(B_F) enclosures
    fourier_cert = {}
    for pname, prof in FOURIER_PROFILES.items():
        p_out = {}
        for idx in ("b", "o"):
            DF = prof[f"DF_{idx}"]
            Af = prof[f"A_{idx}"]
            l2bf = Iv.from_frac(Af) * iv_log2(Iv.from_int(15 * DF) / Iv.from_int(2))
            p_out[f"DF_{idx}"] = str(DF) if DF >= (1 << 53) else DF
            p_out[f"A_{idx}"] = str(Af)
            p_out[f"log2_BF_{idx}_enclosure"] = [fmt_iv_lo(l2bf, 6), fmt_iv_hi(l2bf, 6)]
        fourier_cert[pname] = p_out

    mod1_cert = verify_module_1_lemma_4_3()
    win_lau_q8, win_a6_q8, win_w2_q13, mod2_cert = verify_module_2_windows()
    mod3_cert = verify_module_3_lemma_4_6()

    # Ablation Rungs 1-4 + Rung 5 (Headline)
    res_r1 = certify_composed_theorem(
        name="ABLATION RUNG 1: Lau-b (88.12) + A6 + C1 + A2 + CumDeg + Lau q=8",
        DF_b=FOURIER_PROFILES["Lau"]["DF_b"], A_b=FOURIER_PROFILES["Lau"]["A_b"],
        DF_o=FOURIER_PROFILES["Lau"]["DF_o"], A_o=FOURIER_PROFILES["Lau"]["A_o"],
        win=win_lau_q8,
        D0_int=360 << 77,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z0_frac=Fraction(8, 1),
        z1_frac=Fraction(33, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(84, 100),
        d0_init_frac=Fraction(30, 100),
        target_E_1step=87,
        expected_C_acc=183,
        expected_C_ord=473,
        J_term_offset=20000,
    )

    res_r2 = certify_composed_theorem(
        name="ABLATION RUNG 2: Lau-b (88.12) + Full Stack + q=13 window (y*=1205075)",
        DF_b=FOURIER_PROFILES["Lau"]["DF_b"], A_b=FOURIER_PROFILES["Lau"]["A_b"],
        DF_o=FOURIER_PROFILES["Lau"]["DF_o"], A_o=FOURIER_PROFILES["Lau"]["A_o"],
        win=win_w2_q13,
        D0_int=400 << 76,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z0_frac=Fraction(8, 1),
        z1_frac=Fraction(33, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(84, 100),
        d0_init_frac=Fraction(12, 100),
        target_E_1step=86,
        expected_C_acc=183,
        expected_C_ord=473,
        J_term_offset=20000,
    )

    res_r3 = certify_composed_theorem(
        name="ABLATION RUNG 3: B6-b (69.94 repaired) + Full Stack + q=13 window",
        DF_b=FOURIER_PROFILES["B6"]["DF_b"], A_b=FOURIER_PROFILES["B6"]["A_b"],
        DF_o=FOURIER_PROFILES["B6"]["DF_o"], A_o=FOURIER_PROFILES["B6"]["A_o"],
        win=win_w2_q13,
        D0_int=320 << 61,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z0_frac=Fraction(8, 1),
        z1_frac=Fraction(31, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(84, 100),
        d0_init_frac=Fraction(12, 100),
        target_E_1step=71,
        expected_C_acc=185,
        expected_C_ord=477,
        J_term_offset=2400,
    )

    res_r4 = certify_composed_theorem(
        name="ABLATION RUNG 4: B5-b (67.12) + Full Stack + A6 q=8 window (y*=4412)",
        DF_b=FOURIER_PROFILES["B5"]["DF_b"], A_b=FOURIER_PROFILES["B5"]["A_b"],
        DF_o=FOURIER_PROFILES["B5"]["DF_o"], A_o=FOURIER_PROFILES["B5"]["A_o"],
        win=win_a6_q8,
        D0_int=548 << 58,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z0_frac=Fraction(8, 1),
        z1_frac=Fraction(30, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(84, 100),
        d0_init_frac=Fraction(105, 1000),
        target_E_1step=68,
        expected_C_acc=185,
        expected_C_ord=478,
        J_term_offset=1800,
        assert_B_lt_122=True,
    )

    res_head = certify_composed_theorem(
        name="HEADLINE W2-COMP1: B5-b (67.12) + A6 + C1 + A2 + CumDeg + q=13 window (y*=1205075)",
        DF_b=FOURIER_PROFILES["B5"]["DF_b"], A_b=FOURIER_PROFILES["B5"]["A_b"],
        DF_o=FOURIER_PROFILES["B5"]["DF_o"], A_o=FOURIER_PROFILES["B5"]["A_o"],
        win=win_w2_q13,
        D0_int=31 << 62,
        alpha0_frac=Fraction(1232, 10000),
        g_prop_frac=Fraction(11225, 10000),
        z0_frac=Fraction(8, 1),
        z1_frac=Fraction(30, 1),
        kz_frac=Fraction(14, 100),
        X_exp_frac=Fraction(84, 100),
        d0_init_frac=Fraction(122, 1000),
        target_E_1step=68,
        expected_C_acc=185,
        expected_C_ord=478,
        J_term_offset=1800,
        assert_B_lt_122=True,
    )
    assert res_head["d0_int"] == 160575217812826904906
    assert res_head["lin_exc_Jc_up_iv"].le_iv(Iv.from_frac(Fraction(244, 10 ** 17)))

    # Module 5: ALL FOUR Seed Tiers at Headline d0 = 160575217812826904906
    D0_H = res_head["D0_int"]
    d0_H = res_head["d0_int"]

    tier0 = certify_seed_tier0_1step(D0_H, d0_H, target_E=68)

    m_a1 = d0_H // 40
    ell_a1 = (1130 * (d0_H + m_a1)) // (1000 * 52) + 10
    tier1 = certify_seed_tier1_A1(D0_H, d0_H, D_step=51, p_cap=9, m_a1=m_a1, ell_a1=ell_a1, target_E=63)

    dm_a4 = 35000
    k_a4 = 3 * (10 ** 16)
    L_a4 = (3 * (d0_H + k_a4)) // (2 * dm_a4) + 10000
    tier2 = certify_seed_tier2_A4(D0_H, d0_H, d_max=dm_a4, L=L_a4, k=k_a4, target_E=54)

    L_a3 = 563_000_000_000_000
    k_a3 = (7071 * d0_H) // 10000
    tier3 = certify_seed_tier3_A3(
        D0_H, d0_H, res_head["q_sel"], res_head["H0_up_iv"], res_head["eps_A3_lo_iv"],
        L=L_a3, k=k_a3, target_E=50
    )

    # Module 6: E2 Shifted-Clock Hybrid Census & Uniform-in-t c*(t)
    mod6_cert = verify_module_6_E2_census(
        FOURIER_PROFILES["B5"]["DF_b"], FOURIER_PROFILES["B5"]["A_b"],
        res_head["Z_final_lo_iv"], D0_H, L_a3
    )

    # Theorem 1.3' near-limit linear excess at D_A = 2^{2^{2^{50}}} (< 2^{-2^{47}})
    # For n >= D_A * t: log(n/t) > 2^{2^{50}-1} =: U0, log(U0)/U0 < 2^{50} / 2^{2^{50}-1},
    # C_ord < 2^{10} => C_ord * sqrt(log(U0)/U0) < 2^{10 + 25 + 1} / 2^{2^{49}} < 2^{-2^{47}}!
    assert res_head["C_ord"] < (1 << 10)
    assert 36 < (1 << 49) - (1 << 47)

    return {
        "theorem": "W2-COMP1 Full-Stack Composed Explicit Positive Lower Density Theorem (Audited Stdlib-Only Certificate)",
        "arithmetic_engine": {
            "stdlib_only": True,
            "imports": ["bisect", "decimal", "fractions", "json", "math.isqrt"],
            "third_party_imports": [],
            "time_import": False,
            "float_assertions": 0,
            "float_operations": 0,
            "dyadic_interval_precision_bits": PREC,
            "decimal_formatting_precision": DEC_FMT_PREC,
            "self_test_passed": True,
        },
        "audited_fixes_verified": {
            "fix_4_1_phase3_lc_const_sq_clamp_neg_knots": True,
            "fix_4_2_prop_6_9_B_includes_r_dJc_23_100": True,
            "fix_4_3_lemma_6_8_includes_Delta_Jc_and_monotonicity": True,
            "fix_4_4_prop_6_11_Q_term_13_5_lemma_16_3_3kj_X_and_T_j_mono": True,
            "fix_4_5_E1_exact_M_coeff_Delta_S_frac_and_state_floor": True,
            "fix_5_1_tier1_A1_all_51_intervals_e0_e1_e3_e4": True,
            "fix_5_2_tier0_1step_shifted_a_circ_4D0_plus_2_or_3": True,
            "fix_6_1_E2_shifted_clock_abel_sum_repaired": True,
            "fix_6_2_E2_shifted_clock_lemma_6_13_and_31_10_repaired": True,
            "fix_6_3_uniform_in_t_c_star_dominates_t_neg_25_11": True,
            "module_3_zero_nearest_rounding_leaks_and_decimal_crosscheck": True,
            "hygiene_M_max_2H0_and_d_min_gt_20_asserted": True,
        },
        "fourier_profiles": fourier_cert,
        "module_1_lemma_4_3": mod1_cert,
        "module_2_joint_law_windows": mod2_cert,
        "module_3_lemma_4_6_n0": mod3_cert,
        "module_4_and_7_ablation_and_headline": {
            "rung_1": _strip_iv_fields(res_r1),
            "rung_2": _strip_iv_fields(res_r2),
            "rung_3": _strip_iv_fields(res_r3),
            "rung_4": _strip_iv_fields(res_r4),
            "headline": _strip_iv_fields(res_head),
        },
        "module_5_seed_tiers": {
            "headline_d0": str(d0_H),
            "tier_0_1step": tier0,
            "tier_1_A1_weyl": tier1,
            "tier_2_A4_karatsuba_vmvt": tier2,
            "tier_3_A3_double_shift_phi": tier3,
        },
        "module_6_E2_shifted_clock_census": mod6_cert,
        "headline_summary": {
            "d0": str(d0_H),
            "log2_d0_enclosure": res_head["log2_d0_enclosure"],
            "D_A_tier_0_1step": "2^(2^(2^68))",
            "D_A_tier_1_A1_weyl": "2^(2^(2^63))",
            "D_A_tier_2_A4_karatsuba": "2^(2^(2^54))",
            "D_A_tier_3_A3_double_shift": "2^(2^(2^50))",
            "B_reachability_ub": f"< 2^{res_head['B_bits']} (log2(B_true) <= {res_head['fix_4_2_log2_B_true_ub']})",
            "prop_6_11_T_Jc_ub": res_head["fix_4_4_T_Jc_ub"],
            "prop_7_1_census_composed": "2^(-36) * X / (t^2 * log(t))",
            "prop_7_1_census_standalone_Z_29_1000": "2^(-36) * X / (t^2 * log(t))",
            "prop_7_1_census_standalone_Z_2_neg29": "2^(-84) * X / (t^2 * log(t))",
            "theorem_1_3_uniform_density": "c*(t) = 1 / (t^2 * (1 + 2^(-C) * log(t)) * D_A), C in [2, 2^48]",
            "prop_8_4_C_acc": res_head["C_acc"],
            "prop_8_4_C_ord": res_head["C_ord"],
            "prop_7_1_linear_excess_ub": res_head["prop_7_1_linear_excess_ub"],
            "theorem_1_3_linear_excess_ub": "< 2^(-2^47)",
            "all_checks_passed": True,
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
