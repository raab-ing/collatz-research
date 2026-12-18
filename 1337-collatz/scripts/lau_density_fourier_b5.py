#!/usr/bin/env python3
"""
Deterministic 100% Python stdlib-only exact verifier for Mission B5:
Triangle Exclusion + Gaussian Level-Set Nested-Union Packing Theorem.

Produces deterministic JSON on stdout (zero timestamps / runtime metadata):
  python3 -I W2_stdlib_B5.py > W2_stdlib_B5.json
  python3 -I W2_stdlib_B5.py | cmp - W2_stdlib_B5.json

Arithmetic & Rigor Guarantees:
  - 100% Python 3.10+ stdlib only (fractions, json, math.{comb,factorial,isqrt}).
  - ZERO third-party imports (no mpmath, numpy, scipy).
  - ZERO float() casts and ZERO floating-point math.{log,exp,sqrt,floor,ceil}
    anywhere in the file.
  - Exact outward-rounded dyadic fixed-point intervals IV(lo, hi) representing
    [lo / 2^192, hi / 2^192] (~57.8 decimal digits, zero GCD blowup) + exact
    fractions.Fraction rational arithmetic.
  - Incorporates ALL audited fixes from W2_audit_B5B6.md:
      * Fix 1: l_hi = om_hi (not om_hi - 127) while keeping l_lo = om_lo - 127
        in Wallis peak M_l and sqrt(l_lo / (l_lo - 1/2)).
      * Fix 2: clr_mass uses v1 + 1 (not v1) for Stage-1 departures, covering
        u_1 = 0 when p + x is black.
      * Fix 3: zero float() casts; pure exact integer floor/ceil for
        iv_paid_mass_bound, iv_m12_exclusion, and f_head_exact (with exact
        earliest-jump assertion f_head_exact(k - 1) == prev and prev == K_cap).
      * Fix 4: explicit Lemma 13.25 assertion for b-R3 using actual A_b = 17/10
        (and certified check that Lau's coarse A <= 5/2 fails at D_bad < 2^43).
      * Parentheses check: packing factor rho multiplies the ENTIRE bracket
        (4 * QPACK * N + GAMMA_PK) in all packing routines.
  - Sections 9-12 of Lau (2026) are completely unmodified.
"""

from fractions import Fraction
import json
import math


# ==============================================================================
# EXACT OUTWARD-ROUNDED DYADIC FIXED-POINT INTERVAL ARITHMETIC (P = 192 BITS)
# ==============================================================================
PREC = 192
SCALE = 1 << PREC
EXTRA = 32
QPREC = PREC + EXTRA  # 224 bits internal working precision for transcendentals
QSCALE = 1 << QPREC


def div_floor(a: int, b: int) -> int:
    assert b > 0
    return a // b


def div_ceil(a: int, b: int) -> int:
    assert b > 0
    return -((-a) // b)


class IV:
    """Closed real interval [lo / 2^PREC, hi / 2^PREC] with exact int endpoints."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo: int, hi: int) -> None:
        if lo > hi:
            raise ValueError(f"Invalid IV: lo > hi ({lo} > {hi})")
        self.lo = lo
        self.hi = hi

    @classmethod
    def from_int(cls, n: int) -> "IV":
        v = n << PREC
        return cls(v, v)

    @classmethod
    def from_frac(cls, f: Fraction) -> "IV":
        p = f.numerator
        q = f.denominator
        lo = (p << PREC) // q
        hi = -(((-p) << PREC) // q)
        return cls(lo, hi)

    def __pos__(self) -> "IV":
        return self

    def __neg__(self) -> "IV":
        return IV(-self.hi, -self.lo)

    def __add__(self, other: "IV") -> "IV":
        return IV(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other: "IV") -> "IV":
        return IV(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other: "IV") -> "IV":
        a, b = self.lo, self.hi
        c, d = other.lo, other.hi
        if a >= 0 and c >= 0:
            return IV((a * c) >> PREC, -((-(b * d)) >> PREC))
        p1 = a * c
        p2 = a * d
        p3 = b * c
        p4 = b * d
        lo = min(p1, p2, p3, p4) >> PREC
        hi = -((-max(p1, p2, p3, p4)) >> PREC)
        return IV(lo, hi)

    def __truediv__(self, other: "IV") -> "IV":
        if other.hi < 0:
            return (-self) / (-other)
        if other.lo <= 0:
            raise ZeroDivisionError("Interval division straddling zero")
        a, b = self.lo, self.hi
        c, d = other.lo, other.hi
        lo = (a << PREC) // d if a >= 0 else (a << PREC) // c
        hi = div_ceil(b << PREC, c) if b >= 0 else div_ceil(b << PREC, d)
        return IV(lo, hi)

    def floor_lo(self) -> int:
        """Exact integer floor of lower endpoint (<= floor(u) for all u in self)."""
        return self.lo >> PREC

    def ceil_hi(self) -> int:
        """Exact integer ceiling of upper endpoint (>= ceil(u) for all u in self)."""
        return -((-self.hi) >> PREC)

    def fmt_lo(self, digits: int) -> str:
        """Outward-rounded (downward) decimal string with `digits` fractional digits."""
        val = (self.lo * (10 ** digits)) >> PREC
        return _fmt_scaled_int(val, digits)

    def fmt_hi(self, digits: int) -> str:
        """Outward-rounded (upward) decimal string with `digits` fractional digits."""
        val = -(((-self.hi) * (10 ** digits)) >> PREC)
        return _fmt_scaled_int(val, digits)

    def fmt_nearest_certified(self, digits: int) -> str:
        """
        Nearest-rounded decimal string with `digits` fractional digits, ONLY if
        both endpoints round to the exact same decimal string (zero ambiguity).
        """
        ten = 10 ** digits
        half = SCALE >> 1
        r_lo = (self.lo * ten + half) >> PREC
        r_hi = (self.hi * ten + half) >> PREC
        assert r_lo == r_hi, f"Ambiguous nearest-{digits}dp rounding: {r_lo} != {r_hi}"
        return _fmt_scaled_int(r_lo, digits)

    def fmt_sci_hi(self, sig_digits: int = 4) -> str:
        """Exact integer upward-rounded scientific notation string (zero float)."""
        assert self.hi >= 0
        if self.hi == 0:
            return "0"
        # Find integer e such that 10^e <= hi / 2^PREC < 10^(e+1)
        # Estimate e from bit length, then refine with exact integer comparisons
        approx_e = ((self.hi.bit_length() - 1 - PREC) * 30103) // 100000
        e = approx_e
        while True:
            if e >= 0:
                p_next = (10 ** (e + 1)) << PREC
                p_cur = (10 ** e) << PREC
                if self.hi >= p_next:
                    e += 1
                elif self.hi < p_cur:
                    e -= 1
                else:
                    break
            else:
                # hi / 2^PREC >= 10^(e+1) <=> hi * 10^(-(e+1)) >= 2^PREC
                if self.hi * (10 ** (-(e + 1))) >= SCALE:
                    e += 1
                elif self.hi * (10 ** (-e)) < SCALE:
                    e -= 1
                else:
                    break
        # Scale by 10^(sig_digits - 1 - e) and take exact ceiling
        shift10 = (sig_digits - 1) - e
        if shift10 >= 0:
            mant = div_ceil(self.hi * (10 ** shift10), SCALE)
        else:
            mant = div_ceil(self.hi, SCALE * (10 ** (-shift10)))
        if mant >= 10 ** sig_digits:
            mant //= 10
            e += 1
        s = str(mant)
        frac = s[1:]
        sign_e = "+" if e >= 0 else "-"
        return f"{s[0]}.{frac}e{sign_e}{abs(e):02d}"


def _fmt_scaled_int(val: int, digits: int) -> str:
    neg = val < 0
    v = -val if neg else val
    base = 10 ** digits
    whole, frac = divmod(v, base)
    prefix = "-" if neg else ""
    if digits == 0:
        return f"{prefix}{whole}"
    return f"{prefix}{whole}.{frac:0{digits}d}"


def iv_sqr(x: IV) -> IV:
    if x.lo >= 0:
        return IV((x.lo * x.lo) >> PREC, -((-(x.hi * x.hi)) >> PREC))
    if x.hi <= 0:
        return IV((x.hi * x.hi) >> PREC, -((-(x.lo * x.lo)) >> PREC))
    m = -x.lo if -x.lo > x.hi else x.hi
    return IV(0, -((-(m * m)) >> PREC))


def iv_sqrt(x: IV) -> IV:
    if x.lo < 0:
        raise ValueError("iv_sqrt of negative interval")
    lo = math.isqrt(x.lo << PREC)
    hi_arg = x.hi << PREC
    r = math.isqrt(hi_arg)
    hi = r if r * r == hi_arg else r + 1
    return IV(lo, hi)


def iv_pow_int(x: IV, n: int) -> IV:
    if n == 0:
        return IV_ONE
    if n < 0:
        return IV_ONE / iv_pow_int(x, -n)
    res = IV_ONE
    base = x
    e = n
    while e > 0:
        if e & 1:
            res = res * base
        e >>= 1
        if e > 0:
            base = iv_sqr(base)
    return res


def iv_max(a: IV, b: IV) -> IV:
    return IV(a.lo if a.lo >= b.lo else b.lo, a.hi if a.hi >= b.hi else b.hi)


# ==============================================================================
# CERTIFIED TRANSCENDENTAL CONSTANTS & FUNCTIONS AT QPREC = 224 -> PREC = 192
# ==============================================================================
def _atan_inv_q_Q(q: int) -> tuple[int, int]:
    """Rigorous enclosure of atan(1/q) at scale 2^QPREC using alternating series."""
    assert q >= 2
    s_lo = 0
    s_hi = 0
    q2 = q * q
    qp = q
    k = 0
    while True:
        denom = (2 * k + 1) * qp
        if denom > QSCALE and (k & 1) == 1:
            # k is odd: exact remainder is in (-1/denom, 0) subset (-1/QSCALE, 0)
            s_lo -= 1
            break
        t_lo = QSCALE // denom
        t_hi = div_ceil(QSCALE, denom)
        if (k & 1) == 0:
            s_lo += t_lo
            s_hi += t_hi
        else:
            s_lo -= t_hi
            s_hi -= t_lo
        qp *= q2
        k += 1
    return s_lo, s_hi


def _artanh_rat_Q(a: int, b: int, n_terms: int, bound_inv_t2: int) -> tuple[int, int]:
    """
    Rigorous enclosure of 2 * artanh(a / b) at scale 2^QPREC, for 0 <= a < b
    with (a/b)^2 <= 1 / bound_inv_t2 (bound_inv_t2 >= 2).
    """
    assert 0 <= a < b
    if a == 0:
        return 0, 0
    assert a * a * bound_inv_t2 <= b * b
    t_lo = (a << QPREC) // b
    t_hi = div_ceil(a << QPREC, b)
    t2_lo = (t_lo * t_lo) >> QPREC
    t2_hi = div_ceil(t_hi * t_hi, QSCALE)
    pw_lo = t_lo
    pw_hi = t_hi
    s_lo = 0
    s_hi = 0
    for j in range(n_terms):
        d = 2 * j + 1
        s_lo += pw_lo // d
        s_hi += div_ceil(pw_hi, d)
        pw_lo = (pw_lo * t2_lo) >> QPREC
        pw_hi = div_ceil(pw_hi * t2_hi, QSCALE)
    # Tail: sum_{j >= n_terms} t^(2j+1)/(2j+1) <= t^(2*n_terms+1) / (2*n_terms+1) * B/(B-1)
    tail = div_ceil(pw_hi * bound_inv_t2, (2 * n_terms + 1) * (bound_inv_t2 - 1))
    return 2 * s_lo, 2 * (s_hi + tail)


def _exp_nonneg_Q(r_lo: int, r_hi: int, n_terms: int) -> tuple[int, int]:
    """
    Rigorous enclosure of exp(r) at scale 2^QPREC for 0 <= r_lo/2^Q <= r_hi/2^Q < 1,
    using positive Taylor series up to m = n_terms - 1 plus geometric tail.
    """
    assert 0 <= r_lo <= r_hi < QSCALE
    s_lo = QSCALE
    s_hi = QSCALE
    t_lo = QSCALE
    t_hi = QSCALE
    for m in range(1, n_terms):
        t_lo = (t_lo * r_lo) // (m * QSCALE)
        t_hi = div_ceil(t_hi * r_hi, m * QSCALE)
        s_lo += t_lo
        s_hi += t_hi
    # Next term m = n_terms; since r < 1 and n_terms >= 2, sum_{k>=0} (r/(n+1))^k < 2
    t_next = div_ceil(t_hi * r_hi, n_terms * QSCALE)
    s_hi += 2 * t_next
    return s_lo, s_hi


# Build pi at QPREC via Machin: pi = 16*atan(1/5) - 4*atan(1/239)
_a5_lo, _a5_hi = _atan_inv_q_Q(5)
_a239_lo, _a239_hi = _atan_inv_q_Q(239)
_PI_Q_LO = 16 * _a5_lo - 4 * _a239_hi
_PI_Q_HI = 16 * _a5_hi - 4 * _a239_lo
IV_PI = IV(_PI_Q_LO >> EXTRA, -((-_PI_Q_HI) >> EXTRA))

# Build ln(2) = 2 * artanh(1/3) and LOG_TAB[r] = ln((32 + r) / 32) for r = 0..32
# For r in 1..32, t = r / (64 + r) <= 1/3, so t^2 <= 1/9; (1/3)^165 < 2^-261 << 2^-224
_LN2_Q_LO, _LN2_Q_HI = _artanh_rat_Q(1, 3, 84, 9)
IV_LOG2 = IV(_LN2_Q_LO >> EXTRA, -((-_LN2_Q_HI) >> EXTRA))

_LOG_TAB_Q: list[tuple[int, int]] = [(0, 0)]
for _r in range(1, 32):
    _LOG_TAB_Q.append(_artanh_rat_Q(_r, 64 + _r, 84, 9))
_LOG_TAB_Q.append((_LN2_Q_LO, _LN2_Q_HI))

# Build LN2 / 32 and EXP_TAB[j] = exp(j * ln(2) / 32) for j = 0..31 at scale 2^QPREC
_LN2_32_LO = _LN2_Q_LO >> 5
_LN2_32_HI = div_ceil(_LN2_Q_HI, 32)
_EXP_TAB_Q: list[tuple[int, int]] = [(QSCALE, QSCALE)]
for _j in range(1, 32):
    # j * ln(2) / 32 < 0.7 < 1; 0.7^65 / 65! < 2^-334 << 2^-224
    _EXP_TAB_Q.append(_exp_nonneg_Q(_j * _LN2_32_LO, _j * _LN2_32_HI, 65))


def _log_point_P(u: int) -> tuple[int, int]:
    """Rigorous enclosure of ln(u / 2^PREC) at scale 2^PREC for integer u > 0."""
    assert u > 0
    e = u.bit_length() - 1
    k = e - PREC
    d = 1 << e
    r = (64 * u - 63 * d) // (2 * d)
    p = 32 * u
    q = (32 + r) * d
    a = p - q
    b = p + q
    # Guaranteed |a| / b <= 1/128, so t^2 <= 1/16384; (1/128)^35 = 2^-245 << 2^-224
    if a == 0:
        art_lo = 0
        art_hi = 0
    elif a > 0:
        art_lo, art_hi = _artanh_rat_Q(a, b, 17, 16384)
    else:
        s_lo, s_hi = _artanh_rat_Q(-a, b, 17, 16384)
        art_lo, art_hi = -s_hi, -s_lo
    if k >= 0:
        k_lo = k * _LN2_Q_LO
        k_hi = k * _LN2_Q_HI
    else:
        k_lo = k * _LN2_Q_HI
        k_hi = k * _LN2_Q_LO
    tab_lo, tab_hi = _LOG_TAB_Q[r]
    tot_lo = k_lo + tab_lo + art_lo
    tot_hi = k_hi + tab_hi + art_hi
    return tot_lo >> EXTRA, -((-tot_hi) >> EXTRA)


def iv_log(x: IV) -> IV:
    if x.lo <= 0:
        raise ValueError("iv_log of non-positive interval")
    lo, hi1 = _log_point_P(x.lo)
    if x.lo == x.hi:
        return IV(lo, hi1)
    _, hi = _log_point_P(x.hi)
    return IV(lo, hi)


def _exp_point_P(u: int) -> tuple[int, int]:
    """Rigorous enclosure of exp(u / 2^PREC) at scale 2^PREC for signed integer u."""
    if u == 0:
        return SCALE, SCALE
    # Fast exact underflow check: if u / 2^PREC < -(PREC + 1) * ln(2), then 0 < exp < 2^-PREC
    if u < 0 and ((-u) << EXTRA) > (PREC + 1) * _LN2_Q_HI:
        return 0, 1
    u_q = u << EXTRA
    n = u_q // _LN2_32_HI if u_q >= 0 else u_q // _LN2_32_LO

    def _rem(nn: int) -> tuple[int, int]:
        if nn >= 0:
            return u_q - nn * _LN2_32_HI, u_q - nn * _LN2_32_LO
        return u_q - nn * _LN2_32_LO, u_q - nn * _LN2_32_HI

    r_lo, r_hi = _rem(n)
    while r_lo < 0:
        n -= 1
        r_lo, r_hi = _rem(n)
    while r_lo >= _LN2_32_HI:
        n += 1
        r_lo, r_hi = _rem(n)
    assert 0 <= r_lo <= r_hi and r_hi * 16 <= QSCALE

    # r <= 1/16 => (1/16)^31 / 31! < 2^-236 << 2^-224
    er_lo, er_hi = _exp_nonneg_Q(r_lo, r_hi, 31)
    k, j = divmod(n, 32)
    ej_lo, ej_hi = _EXP_TAB_Q[j]
    v_lo = (er_lo * ej_lo) >> QPREC
    v_hi = div_ceil(er_hi * ej_hi, QSCALE)
    shift = k - EXTRA
    if shift >= 0:
        return v_lo << shift, v_hi << shift
    s = -shift
    return v_lo >> s, -((-v_hi) >> s)


def iv_exp(x: IV) -> IV:
    lo, hi1 = _exp_point_P(x.lo)
    if x.lo == x.hi:
        return IV(lo, hi1)
    _, hi = _exp_point_P(x.hi)
    return IV(lo, hi)


def iv_pow(x: IV, y: IV) -> IV:
    return iv_exp(y * iv_log(x))


def verify_iv_primitives() -> dict:
    """Self-verify dyadic interval arithmetic against exact identities & known digits."""
    # Check pi to 40 digits
    pi_lo_ref = IV.from_frac(Fraction(31415926535897932384626433832795028841971, 10**40))
    pi_hi_ref = IV.from_frac(Fraction(31415926535897932384626433832795028841972, 10**40))
    assert pi_lo_ref.lo <= IV_PI.lo <= IV_PI.hi <= pi_hi_ref.hi
    # Check ln(2) to 40 digits
    ln2_lo_ref = IV.from_frac(Fraction(6931471805599453094172321214581765680755, 10**40))
    ln2_hi_ref = IV.from_frac(Fraction(6931471805599453094172321214581765680756, 10**40))
    assert ln2_lo_ref.lo <= IV_LOG2.lo <= IV_LOG2.hi <= ln2_hi_ref.hi
    # Round-trip checks: exp(log(x)) contains x, log(exp(y)) contains y, sqrt(x)^2 contains x
    for f in (
        Fraction(1, 1000),
        Fraction(1, 3),
        Fraction(1, 1),
        Fraction(2, 1),
        Fraction(9, 1),
        Fraction(10**6, 1),
        Fraction(1 << 50, 1),
    ):
        x = IV.from_frac(f)
        rt = iv_exp(iv_log(x))
        assert rt.lo <= x.lo and x.hi <= rt.hi
        sq = iv_sqr(iv_sqrt(x))
        assert sq.lo <= x.lo and x.hi <= sq.hi
    for y_int in (-40, -10, -1, 0, 1, 10, 40):
        y = IV.from_int(y_int)
        rt = iv_log(iv_exp(y))
        assert rt.lo <= y.lo and y.hi <= rt.hi
    return {
        "pi": [IV_PI.fmt_lo(30), IV_PI.fmt_hi(30)],
        "ln2": [IV_LOG2.fmt_lo(30), IV_LOG2.fmt_hi(30)],
        "lambda_log2_over_log9": [IV_LAM.fmt_lo(30), IV_LAM.fmt_hi(30)],
        "gamma_max_log9_over_log2": [IV_GAMMA_MAX.fmt_lo(30), IV_GAMMA_MAX.fmt_hi(30)],
    }


# ==============================================================================
# EXACT CONSTANTS FROM LAU (2026) — SECTIONS 9-12 COMPLETELY UNCHANGED
# ==============================================================================
IV_ZERO = IV.from_int(0)
IV_ONE = IV.from_int(1)
IV_TWO = IV.from_int(2)
IV_FOUR = IV.from_int(4)
IV_SIX = IV.from_int(6)
IV_HALF = IV.from_frac(Fraction(1, 2))
IV_QUARTER = IV.from_frac(Fraction(1, 4))
IV_127 = IV.from_int(127)
IV_148 = IV.from_int(148)
IV_8192 = IV.from_int(8192)
IV_INV_8000 = IV.from_frac(Fraction(1, 8000))
IV_5_4 = IV.from_frac(Fraction(5, 4))

Z_STAR = Fraction(133, 3125)
EPS_STAR = Fraction(37037, 10**6)
CHI_STAR = Fraction(63, 2500)
QPACK = Fraction(1527079, 5000000)
GAMMA_PK = Fraction(2113, 500)
A_O = Fraction(21193, 10000)
A_B = Fraction(17, 10)
S_O = Fraction(3, 2)
S_B = Fraction(2, 1)

# Exact Lemma 13.12(2) cost-table aggregates (UNMODIFIED!)
SH_17 = Fraction(149160843578876007, 53687091200000000)
DH_17 = Fraction(90751350494755481, 21474836480000000)
SH_35 = Fraction(319022353342658719, 107374182400000000)
DH_35 = Fraction(258514465939645767, 53687091200000000)

# Derived interval constants
IV_LOG9 = iv_log(IV.from_int(9))
IV_LAM = IV_LOG2 / IV_LOG9
IV_LAM0 = IV_LAM - IV_QUARTER
IV_GAMMA_MAX = IV_LOG9 / IV_LOG2
IV_QPACK = IV.from_frac(QPACK)
IV_4_QPACK = IV_FOUR * IV_QPACK
IV_GAMMA_PK = IV.from_frac(GAMMA_PK)
IV_Z = IV.from_frac(Z_STAR)
IV_SH17 = IV.from_frac(SH_17)
IV_DH17 = IV.from_frac(DH_17)
IV_SH35 = IV.from_frac(SH_35)
IV_DH35 = IV.from_frac(DH_35)
IV_1_M_SH17_4 = IV_ONE - IV_SH17 / IV_FOUR
IV_1_M_SH35_4 = IV_ONE - IV_SH35 / IV_FOUR
IV_HOEFF_COEF = IV.from_frac(Fraction(65459, 16384))
IV_077 = IV.from_frac(Fraction(77, 100))
IV_077_POW4 = IV.from_frac(Fraction(77, 100) ** 4)
IV_A_B = IV.from_frac(A_B)
IV_A_O = IV.from_frac(A_O)
IV_S_O = IV.from_frac(S_O)
IV_CHI_32 = IV.from_frac(CHI_STAR / 32)
IV_LOG_5_4 = iv_log(IV_5_4)
IV_INV_FAC = [IV.from_frac(Fraction(1, math.factorial(j))) for j in range(21)]


# ==============================================================================
# EXACT RATIONAL GENERATING FUNCTIONS & WITNESS FINDERS (Lemma 10.8(4))
# ==============================================================================
def Vnc_exact(y: Fraction) -> Fraction:
    return y * y / ((2 - y) ** 2) - Fraction(3, 16) * (y ** 4) - Fraction(1, 8) * (y ** 5)


def V_exact(y: Fraction) -> Fraction:
    vnc = Vnc_exact(y)
    assert vnc < 1, f"Vnc({y}) >= 1"
    return (Fraction(3, 16) * (y ** 4) + Fraction(1, 8) * (y ** 5)) / (1 - vnc)


def G_exact(X: Fraction, y: Fraction) -> Fraction:
    vnc = Vnc_exact(y)
    assert X * vnc < 1, "X * Vnc >= 1"
    return X * (Fraction(3, 16) * (y ** 4) + Fraction(1, 8) * (y ** 5)) / (1 - X * vnc)


def _mu_V_exact(y: Fraction) -> Fraction:
    """Exact rational logarithmic derivative y * V'(y) / V(y), strictly increasing in y."""
    a = Fraction(3, 16) * (y ** 4) + Fraction(1, 8) * (y ** 5)
    ap = Fraction(3, 4) * (y ** 3) + Fraction(5, 8) * (y ** 4)
    two_m_y = 2 - y
    vnc = (y * y) / (two_m_y ** 2) - a
    vncp = (4 * y) / (two_m_y ** 3) - ap
    return y * (ap / a + vncp / (1 - vnc))


def _mu_H_exact(x: Fraction, sign: int):
    """Exact rational x * H_sign'(x) / H_sign(x) for H_s(x) = G(x^(4s), x^(-s)), None if >= pole."""
    if sign > 0:
        X = x ** 4
        y = Fraction(1, 1) / x
    else:
        X = Fraction(1, 1) / (x ** 4)
        y = x
    a = Fraction(3, 16) * (y ** 4) + Fraction(1, 8) * (y ** 5)
    ap = Fraction(3, 4) * (y ** 3) + Fraction(5, 8) * (y ** 4)
    two_m_y = 2 - y
    vnc = (y * y) / (two_m_y ** 2) - a
    if X * vnc >= 1:
        return None
    vncp = (4 * y) / (two_m_y ** 3) - ap
    return sign * (4 - (y * ap) / a + X * (4 * vnc - y * vncp) / (1 - X * vnc))


def find_best_rational_y_clr(G: int, h: int) -> Fraction:
    """Exact rational bisection for y in (0.5, 0.999999) minimizing h*log V(y) - G*log y."""
    target = Fraction(G, h)
    den = 10**6
    lo, hi = 500000, 999999
    while lo < hi:
        mid = (lo + hi) // 2
        if _mu_V_exact(Fraction(mid, den)) < target:
            lo = mid + 1
        else:
            hi = mid
    return Fraction(lo, den)


def find_best_rational_y_xl(v: int, Xl: int) -> Fraction:
    """Exact rational bisection for y in (1.000001, 1.074) minimizing v*log V(y) - Xl*log y."""
    target = Fraction(Xl, v)
    den = 10**6
    lo, hi = 1000001, 1074000
    while lo < hi:
        mid = (lo + hi) // 2
        if _mu_V_exact(Fraction(mid, den)) < target:
            lo = mid + 1
        else:
            hi = mid
    return Fraction(lo, den)


def find_best_rational_x_xd(v: int, Xd: int, sign: int) -> Fraction:
    """Exact rational bisection for x in (1.000001, 1.038) minimizing v*log H_s(x) - 4*Xd*log x."""
    target = Fraction(4 * Xd, v)
    den = 10**6
    lo, hi = 1000001, 1038000
    while lo < hi:
        mid = (lo + hi) // 2
        mu = _mu_H_exact(Fraction(mid, den), sign)
        if mu is not None and mu < target:
            lo = mid + 1
        else:
            hi = mid
    return Fraction(lo, den)


def verify_clr_logp(G: int, h: int) -> IV:
    """Exact rational witness enclosure of log(V(y)^h * y^(-G)) for slow clearing."""
    y = find_best_rational_y_clr(G, h)
    Vy = V_exact(y)
    return IV.from_int(h) * iv_log(IV.from_frac(Vy)) - IV.from_int(G) * iv_log(IV.from_frac(y))


def verify_clr_bound(G: int, h: int) -> IV:
    return iv_exp(verify_clr_logp(G, h))


def verify_xl_logp(v: int, Xl: int) -> IV:
    """Exact rational witness enclosure of log(V(y)^v * y^(-Xl)) for vertical deviation."""
    y = find_best_rational_y_xl(v, Xl)
    Vy = V_exact(y)
    return IV.from_int(v) * iv_log(IV.from_frac(Vy)) - IV.from_int(Xl) * iv_log(IV.from_frac(y))


def verify_xl_bound(v: int, Xl: int) -> IV:
    return iv_exp(verify_xl_logp(v, Xl))


def verify_xd_bound(v: int, Xd: int) -> IV:
    """Exact rational witness enclosure of Doob barrier for horizontal drift-free deviation."""
    xp = find_best_rational_x_xd(v, Xd, +1)
    xm = find_best_rational_x_xd(v, Xd, -1)
    Gp = G_exact(xp ** 4, Fraction(1, 1) / xp)
    Gm = G_exact(Fraction(1, 1) / (xm ** 4), xm)
    assert Gp >= 1 and Gm >= 1, "Jensen violated in Doob barrier"
    p1 = iv_exp(IV.from_int(v) * iv_log(IV.from_frac(Gp)) - IV.from_int(4 * Xd) * iv_log(IV.from_frac(xp)))
    p2 = iv_exp(IV.from_int(v) * iv_log(IV.from_frac(Gm)) - IV.from_int(4 * Xd) * iv_log(IV.from_frac(xm)))
    return p1 + p2


_CACHE_HGAP: dict[tuple[int, Fraction], int] = {}
_CACHE_XL: dict[tuple[int, Fraction], int] = {}
_CACHE_XD: dict[tuple[int, Fraction], int] = {}


def compute_h_gap_int(G: int, target_logp: Fraction) -> int:
    """Minimal integer h_gap(G) certified via exact rational witness to have log(p) <= target_logp."""
    key = (G, target_logp)
    if key in _CACHE_HGAP:
        return _CACHE_HGAP[key]
    target_iv = IV.from_frac(target_logp)
    lo = max(1, (G * 5) // 64)
    hi = max(lo + 50, G // 4 + 20)
    while verify_clr_logp(G, hi).hi > target_iv.lo:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if verify_clr_logp(G, mid).hi <= target_iv.lo:
            hi = mid
        else:
            lo = mid + 1
    assert verify_clr_logp(G, lo).hi <= target_iv.lo
    _CACHE_HGAP[key] = lo
    return lo


def compute_xl_int(v: int, target_logp: Fraction) -> int:
    key = (v, target_logp)
    if key in _CACHE_XL:
        return _CACHE_XL[key]
    target_iv = IV.from_frac(target_logp)
    lo = (64 * v) // 5 + 1
    hi = 16 * v + 3000
    while verify_xl_logp(v, hi).hi > target_iv.lo:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if verify_xl_logp(v, mid).hi <= target_iv.lo:
            hi = mid
        else:
            lo = mid + 1
    assert verify_xl_logp(v, lo).hi <= target_iv.lo
    _CACHE_XL[key] = lo
    return lo


def compute_xd_int(v: int, target_logp: Fraction) -> int:
    key = (v, target_logp)
    if key in _CACHE_XD:
        return _CACHE_XD[key]
    target_p_iv = iv_exp(IV.from_frac(target_logp))
    lo = 1
    hi = 2 * v + 1000
    while verify_xd_bound(v, hi).hi > target_p_iv.lo:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if verify_xd_bound(v, mid).hi <= target_p_iv.lo:
            hi = mid
        else:
            lo = mid + 1
    assert verify_xd_bound(v, lo).hi <= target_p_iv.lo
    _CACHE_XD[key] = lo
    return lo


# ==============================================================================
# MODULE 1: LAU (2026) EXACT BASELINE (Table 1, Lemmas A.4, A.6, A.9)
# ==============================================================================
def verify_lau_baseline() -> dict:
    K_b = [718, 268, 1024, 1 << 30]
    p_b = [169]
    for i in range(3):
        Si = K_b[i] * (p_b[i] + 1)
        p_b.append(p_b[i] + div_ceil(3 * Si, 25) + 500 + 168 + 1)
    assert p_b == [169, 15486, 514217, 63701994]
    Vb, Pb = p_b[2] + 1, p_b[3] + 1
    R_Om_b = 45 * Vb
    Om_b = R_Om_b * R_Om_b
    D_bad_b = (1 << 21) * (Pb + 64)
    D_sc_b = 2 + Pb + Om_b // 2
    D_star_b = max(D_bad_b, D_sc_b)
    D_F_b = 2 * D_star_b + 6
    assert R_Om_b == 23139810 and Om_b == 535450806836100
    assert D_bad_b == 133592900435968 and D_sc_b == 267725467120047 and D_F_b == 535450934240100
    log2_BF_b = IV_A_B * iv_log(IV.from_frac(Fraction(15 * D_F_b, 2))) / IV_LOG2
    assert log2_BF_b.lo > IV.from_frac(Fraction(881188851176, 10**10)).hi
    assert log2_BF_b.hi < IV.from_frac(Fraction(881188851177, 10**10)).lo
    assert log2_BF_b.fmt_nearest_certified(6) == "88.118885"

    K_o = [4638, 1622, 1253, 971, 754, 587, 458, 359, 292, 1 << 30, 1 << 30]
    p_o = [193]
    for i in range(10):
        Si = K_o[i] * (p_o[i] + 1)
        p_o.append(p_o[i] + div_ceil(113 * Si, 1000) + 10100 + 192 + 1)
    Vo, Po = p_o[9] + 1, p_o[10] + 1
    assert Vo == 141268071302011590394
    assert Po == 17140454471732661035095372256
    R_Om_o = (1231 * Vo + 3) // 4
    Om_o = R_Om_o * R_Om_o
    D_sc_o = 2 + Po + (2 * Om_o) // 3
    D_F_o = 2 * D_sc_o + 6
    assert R_Om_o == 43475248943194066943754
    assert D_F_o == 2520129694230262480456458703308924761123561210
    log2_BF_o = IV_A_O * iv_log(IV.from_frac(Fraction(15 * D_F_o, 2))) / IV_LOG2
    assert log2_BF_o.lo > IV.from_frac(Fraction(3257939550287, 10**10)).hi
    assert log2_BF_o.hi < IV.from_frac(Fraction(3257939550288, 10**10)).lo
    assert log2_BF_o.fmt_nearest_certified(6) == "325.793955"

    return {
        "b": {
            "p_schedule": p_b,
            "V": Vb,
            "P": Pb,
            "R_Om": R_Om_b,
            "Om": Om_b,
            "D_bad": D_bad_b,
            "D_sc": D_sc_b,
            "D_star": D_star_b,
            "D_F": D_F_b,
            "log2_BF_enclosure_9dp": [log2_BF_b.fmt_lo(9), log2_BF_b.fmt_hi(9)],
            "log2_BF_6dp": log2_BF_b.fmt_nearest_certified(6),
        },
        "o": {
            "V": Vo,
            "P": Po,
            "R_Om": R_Om_o,
            "Om": Om_o,
            "D_sc": D_sc_o,
            "D_star": D_sc_o,
            "D_F": D_F_o,
            "log2_BF_enclosure_9dp": [log2_BF_o.fmt_lo(9), log2_BF_o.fmt_hi(9)],
            "log2_BF_6dp": log2_BF_o.fmt_nearest_certified(6),
        },
    }


# ==============================================================================
# MODULE 2: CORE ANALYTIC LEMMAS & ADVERSARIAL GEOMETRIC / BRUTE-FORCE TESTS
# ==============================================================================
def iv_paid_mass_bound(omega_min_iv: IV) -> IV:
    """
    Rigorous outward-rounded upper bound on sum_x F_tilde_e(x) for ALL
    omega >= omega_min_iv (Fix 3: exact integer floor_lo, zero float!).
    """
    om_lo_int = omega_min_iv.floor_lo()
    assert om_lo_int >= 680
    om_lo = IV.from_int(om_lo_int)
    peak = IV_ONE / iv_sqrt(IV_TWO * IV_PI * (om_lo - IV.from_frac(Fraction(31, 2))))
    u_lo = IV.from_frac(Fraction(om_lo_int - 39, 16))
    exp_arg = IV_TWO * iv_sqr(u_lo) / IV.from_int(om_lo_int - 1)
    tail = IV_HOEFF_COEF * iv_exp(-exp_arg)
    b17 = IV_1_M_SH17_4 + IV_DH17 * peak + tail
    b35 = IV_1_M_SH35_4 + IV_DH35 * peak + tail
    return iv_max(b17, b35)


def verify_core_lemmas() -> dict:
    # 2a. Lemma B5.1: Wallis binomial peak
    for m in range(100):
        assert (4 * m + 5) * (2 * m + 1) ** 2 - (4 * m + 1) * (2 * m + 2) ** 2 == 1
    for l in range(2, 201):
        N = l - 1
        max_R = max(Fraction(math.comb(N, 2 * r - 3), 1 << l) for r in range(2, (N + 3) // 2 + 1))
        wallis_rhs = IV_ONE / iv_sqrt(IV_TWO * IV_PI * (IV.from_int(l) - IV_HALF))
        assert IV.from_frac(max_R).hi < wallis_rhs.lo, f"Wallis failed at l={l}"

    # 2b. Lemma B5.2: Exact Gaussian Level-Set Envelope
    for l in range(4, 251):
        N = l - 1
        vals = sorted(
            [Fraction(math.comb(N, 2 * r - 3), 1 << l) for r in range(2, (N + 3) // 2 + 1)],
            reverse=True,
        )
        Ml = IV_ONE / iv_sqrt(IV_TWO * IV_PI * (IV.from_int(l) - IV_HALF))
        iv_l = IV.from_int(l)
        for k, val in enumerate(vals, start=1):
            rhs = Ml * iv_exp(IV.from_int(-2 * (k - 1) ** 2) / iv_l)
            assert IV.from_frac(val).hi < rhs.lo, f"Gaussian envelope failed at l={l}, k={k}"

    # 2c. Proposition B5.0: Sharpness counterexample for Lemma 13.11(4)
    l_ce = 10000
    sqrt_2pi_l = iv_sqrt(IV_TWO * IV_PI * IV.from_int(l_ce))
    ce_ratios = {}
    for N_test, min_ratio_frac in (
        (5, Fraction(995, 1000)),
        (10, Fraction(990, 1000)),
        (20, Fraction(960, 1000)),
    ):
        r_mode = (l_ce + 5) // 4
        r_start = r_mode - N_test // 2
        exact_sum = sum(
            Fraction(math.comb(l_ce - 1, 2 * r - 3), 1 << l_ce)
            for r in range(r_start, r_start + N_test)
        )
        asymp = IV.from_int(N_test) / sqrt_2pi_l
        ratio = IV.from_frac(exact_sum) / asymp
        assert ratio.lo > IV.from_frac(min_ratio_frac).hi
        ce_ratios[str(N_test)] = [ratio.fmt_lo(6), ratio.fmt_hi(6)]

    # 2d. Lemma B5.3(1): Brute-force verification on l=400, N=5, d=40 WITH sqrt(l/(l-1/2))!
    l_bf, N_bf, d_bf = 400, 5, 40
    iv_l_bf = IV.from_int(l_bf)
    Ml_bf = IV_ONE / iv_sqrt(IV_TWO * IV_PI * (iv_l_bf - IV_HALF))
    wf_bf = iv_sqrt(iv_l_bf / (iv_l_bf - IV_HALF))
    a_bf = IV.from_int(d_bf - N_bf + 1)
    e_bf = iv_exp(-IV_TWO * iv_sqr(a_bf) / iv_l_bf)
    bnd_bf = IV.from_int(N_bf) * (Ml_bf * (IV_ONE + e_bf) + (wf_bf / IV.from_int(4 * d_bf)) * e_bf)
    max_exact = Fraction(0)
    for shift in range(d_bf):
        s = Fraction(0)
        for z0 in range(-200, 400, d_bf):
            for r in range(z0 + shift, z0 + shift + N_bf):
                if 2 <= r and 0 <= 2 * r - 3 <= l_bf - 1:
                    s += Fraction(math.comb(l_bf - 1, 2 * r - 3), 1 << l_bf)
        if s > max_exact:
            max_exact = s
    max_exact_iv = IV.from_frac(max_exact)
    assert max_exact_iv.hi < bnd_bf.lo

    # 2e. Lemma B5.3(2): Brute-force verification of Nested Union of Intersections at l=600
    l_n = 600
    N1_n = 6
    d1_n = [25, 45]
    N2_n = [35, 60]
    d2_n = [125, 200]
    m12_n = [2, 2]
    r_mode_n = 151
    grid0 = [r_mode_n - 3 + k * d1_n[0] for k in range(-15, 16)]
    W0_anchors = []
    for shift in range(-10, 15, 5):  # step 5*25 = 125 == d2_n[0], span 25 + 6 = 31 <= N2_n[0]=35
        grp = [grid0[15 + shift + idx] for idx in (0, 1) if 0 <= 15 + shift + idx < len(grid0)]
        if grp:
            assert (grp[-1] + N1_n - grp[0]) <= N2_n[0]
            W0_anchors.extend(grp)
    W1_anchors = []
    for shift in range(-8, 16, 8):  # step 8*25 = 200 == d2_n[1], span 50 + 6 = 56 <= N2_n[1]=60
        grp = [grid0[15 + shift + idx] for idx in (-1, 1) if 0 <= 15 + shift + idx < len(grid0)]
        if grp:
            assert (grp[-1] + N1_n - grp[0]) <= N2_n[1]
            if len(grp) == 2:
                assert grp[1] - grp[0] >= d1_n[1]
            W1_anchors.extend(grp)
    W_anchors = sorted(set(W0_anchors) | set(W1_anchors))
    for a_prev, a_cur in zip(W_anchors, W_anchors[1:]):
        assert a_cur - a_prev >= d1_n[0]
    W_cols = set()
    for z in W_anchors:
        for i in range(N1_n):
            W_cols.add(z + i)
    exact_n = sum(
        Fraction(math.comb(l_n - 1, 2 * r - 3), 1 << l_n)
        for r in W_cols
        if 2 <= r and 0 <= 2 * r - 3 <= l_n - 1
    )
    iv_ln = IV.from_int(l_n)
    Ml_n = IV_ONE / iv_sqrt(IV_TWO * IV_PI * (iv_ln - IV_HALF))
    wf_n = iv_sqrt(iv_ln / (iv_ln - IV_HALF))

    def fh_n(k: int) -> int:
        a0 = 1 + (k + N1_n - 2) // d1_n[0]
        s_val = sum(min(1 + (k + N1_n - 2) // d1_n[j], m12_n[j]) for j in range(2))
        return min(a0, s_val)

    prev_n = fh_n(1)
    head_n = IV.from_int(prev_n)
    for k in range(2, 500):
        cur_n = fh_n(k)
        if cur_n > prev_n:
            head_n = head_n + IV.from_int(cur_n - prev_n) * iv_exp(IV.from_int(-2 * (k - 1) ** 2) / iv_ln)
            prev_n = cur_n
    tail_n = IV_ZERO
    for j in range(2):
        a2_n = IV.from_int(d2_n[j] - N2_n[j] + 1)
        e2_n = iv_exp(-IV_TWO * iv_sqr(a2_n) / iv_ln)
        t1_n = IV.from_int(m12_n[j]) * (
            IV.from_frac(Fraction(1, 4 * d2_n[j])) + IV.from_frac(Fraction(N2_n[j] - 2, d2_n[j])) * Ml_n * e2_n
        )
        t2_n = IV.from_int(m12_n[j]) * (Ml_n + wf_n / IV.from_int(4 * d2_n[j])) * e2_n
        tail_n = tail_n + (t1_n if t1_n.hi <= t2_n.hi else t2_n)
    bnd_n = IV.from_int(N1_n) * (Ml_n * head_n + tail_n)
    exact_n_iv = IV.from_frac(exact_n)
    assert exact_n_iv.hi < bnd_n.lo

    # 2f. Theorem B5.4(3): Adversarial geometric stress-test of Triangle Exclusion (pure IV, zero float!)
    Xo_t, Xl1_t, Xd1_t, Xl2_t, Xd2_t = 145, 13000, 200, 100000, 700
    W1_t = IV.from_int(Xo_t + Xl1_t)
    W2_t = IV.from_int(Xo_t + Xl2_t)
    R1_t = IV_LAM * IV.from_int(Xo_t) + IV_LAM0 * IV.from_int(Xl1_t) + IV.from_int(Xd1_t)
    L1_t = IV_QUARTER * IV.from_int(Xl1_t) + IV.from_int(Xd1_t)
    B1_t = R1_t + L1_t + IV_ONE
    R2_t = IV_LAM * IV.from_int(Xo_t) + IV_LAM0 * IV.from_int(Xl2_t) + IV.from_int(Xd2_t)
    L2_t = IV_QUARTER * IV.from_int(Xl2_t) + IV.from_int(Xd2_t)
    B2_t = R2_t + L2_t + IV_ONE
    te_cases = []
    for G1_t in (25000, 57344, 93517, 195864, 491041):
        d1_t = IV_LAM * (IV.from_int(G1_t) - W1_t)
        assert d1_t.lo > 0

        def _max_pts_iv(L_iv: IV) -> int:
            if L_iv.hi <= 0:
                return 0
            return (L_iv / d1_t).ceil_hi()

        mA_t = _max_pts_iv((B2_t - IV_ONE) + (B1_t - IV_ONE) - IV_LAM * IV.from_int(G1_t))
        mB_t = _max_pts_iv((L2_t + R1_t) - d1_t) + _max_pts_iv((R2_t + L1_t) - IV_LAM * IV.from_int(G1_t))
        m_excl_t = max(mA_t, mB_t)
        worst_packed = 0
        step_d1 = d1_t.floor_lo() + 1  # strictly > d1
        W1_int = Xo_t + Xl1_t
        W2_int = Xo_t + Xl2_t
        for h2 in (0, 100, W1_int // 2, W1_int, G1_t // 2, G1_t - 1, G1_t, G1_t + 1, (G1_t + W2_int) // 2, W2_int):
            if h2 < 0 or h2 > W2_int:
                continue
            lo_z = -(L2_t + R1_t)
            hi_z = R2_t + L1_t - IV_LAM * IV.from_int(h2)
            if h2 >= G1_t:
                x = lo_z.floor_lo() + 1
                cnt = 0
                while (x << PREC) < hi_z.hi:
                    cnt += 1
                    x += step_d1
            else:
                x = lo_z.floor_lo() + 1
                cnt_l = 0
                while (x << PREC) < (-d1_t).hi:
                    cnt_l += 1
                    x += step_d1
                x = (IV_LAM * IV.from_int(G1_t - h2)).floor_lo() + 1
                cnt_r = 0
                while (x << PREC) < hi_z.hi:
                    cnt_r += 1
                    x += step_d1
                cnt = cnt_l + cnt_r
            if cnt > worst_packed:
                worst_packed = cnt
        assert worst_packed <= m_excl_t
        te_cases.append({"G1": G1_t, "worst_packed": worst_packed, "m_excl": m_excl_t, "mA": mA_t, "mB": mB_t})

    # 2g. Exact Lemma 13.18(2) affine reduction for all N >= 4
    for Sh_s, Dh_s in ((SH_17, DH_17), (SH_35, DH_35)):
        slope_diff = Sh_s - 4 + 4 * QPACK
        assert slope_diff > 0
        assert Dh_s - 4 * slope_diff < GAMMA_PK

    # 2h. Sharpened Lemma 14.3 (Case 2 at omega >= 2^24 for index b)
    b_24 = iv_paid_mass_bound(IV.from_int(1 << 24))
    case2_lhs = b_24 * iv_pow(IV.from_frac(Fraction(2048, 1023)), IV_A_B)
    assert case2_lhs.hi < IV.from_frac(Fraction(999, 1000)).lo

    return {
        "lemma_B5_1_wallis_peak": {
            "induction_identities_checked": 100,
            "l_range_checked": [2, 200],
            "passed": True,
        },
        "lemma_B5_2_gaussian_envelope": {
            "l_range_checked": [4, 250],
            "passed": True,
        },
        "proposition_B5_0_sharpness_counterexample": {
            "l": l_ce,
            "N_ratios_6dp": ce_ratios,
            "passed": True,
        },
        "lemma_B5_3_1_brute_force_single": {
            "l": l_bf,
            "N": N_bf,
            "d": d_bf,
            "wallis_factor_included": True,
            "exact_worst_6dp": [max_exact_iv.fmt_lo(6), max_exact_iv.fmt_hi(6)],
            "bound_6dp": [bnd_bf.fmt_lo(6), bnd_bf.fmt_hi(6)],
            "passed": True,
        },
        "lemma_B5_3_2_brute_force_nested": {
            "l": l_n,
            "exact_6dp": [exact_n_iv.fmt_lo(6), exact_n_iv.fmt_hi(6)],
            "bound_6dp": [bnd_n.fmt_lo(6), bnd_n.fmt_hi(6)],
            "passed": True,
        },
        "theorem_B5_4_3_triangle_exclusion_stress": {
            "cases": te_cases,
            "passed": True,
        },
        "lemma_13_18_2_exact_affine": {
            "N_min": 4,
            "passed": True,
        },
        "lemma_14_3_case2_omega_2p24": {
            "omega_cutoff": 1 << 24,
            "b_omega_upper_7dp": b_24.fmt_hi(7),
            "case2_lhs_upper_7dp": case2_lhs.fmt_hi(7),
            "threshold": "999/1000",
            "passed": True,
        },
    }


# ==============================================================================
# PRECOMPUTED PACKING DESCRIPTORS (EXACT INTEGER f_head, ZERO FLOAT!)
# ==============================================================================
def iv_dims(v: int, Xo: int, Xl_map: dict[int, int], Xd_map: dict[int, int]):
    Xl = IV.from_int(Xl_map[v])
    Xd = IV.from_int(Xd_map[v])
    W = IV.from_int(Xo + Xl_map[v])
    R_off = IV_LAM * IV.from_int(Xo) + IV_LAM0 * Xl + Xd
    L_off = IV_QUARTER * Xl + Xd
    B = R_off + L_off + IV_ONE
    return Xl, W, Xd, R_off, L_off, B


def iv_m12_exclusion(v1: int, G1: int, v2: int, Xo: int, Xl_map: dict[int, int], Xd_map: dict[int, int]) -> int:
    """Fix 3: Pure exact integer ceil_hi Triangle Exclusion bound (ZERO float!)."""
    _, W1, _, R1, L1, B1 = iv_dims(v1, Xo, Xl_map, Xd_map)
    _, W2, _, R2, L2, B2 = iv_dims(v2, Xo, Xl_map, Xd_map)
    d1 = IV_LAM * (IV.from_int(G1) - W1)
    assert d1.lo > 0, f"d1 <= 0 at v1={v1}, G1={G1}"

    def max_pts_open(L_iv: IV) -> int:
        if L_iv.hi <= 0:
            return 0
        return (L_iv / d1).ceil_hi()

    len_A = (B2 - IV_ONE) + (B1 - IV_ONE) - IV_LAM * IV.from_int(G1)
    mA = max_pts_open(len_A)
    len_BL = (L2 + R1) - d1
    len_BR = (R2 + L1) - IV_LAM * IV.from_int(G1)
    mB = max_pts_open(len_BL) + max_pts_open(len_BR)
    return max(mA, mB)


class SingleTerm:
    __slots__ = ("pref", "inv_4d", "n_m2_over_d", "one_plus_nm2_d", "neg2_a2")

    def __init__(self, v: int, G: int, e_iv: IV, Xo: int, Hpk: int, Xl_map: dict, Xd_map: dict):
        _, W, _, _, _, B = iv_dims(v, Xo, Xl_map, Xd_map)
        A = IV.from_int(G) - W
        assert A.lo > 0, f"A <= 0 for v={v}, G={G}"
        N = B + IV.from_int(Hpk)
        d = IV_LAM * A
        assert N.hi < d.lo, f"N >= d for v={v}, G={G}"
        a = d - N + IV_ONE
        assert a.lo > 0
        # Parentheses preserved: rho multiplies the ENTIRE bracket (4 * QPACK * N + GAMMA_PK)!
        self.pref = e_iv * (IV_4_QPACK * N + IV_GAMMA_PK)
        self.inv_4d = IV_ONE / (IV_FOUR * d)
        self.n_m2_over_d = (N - IV_TWO) / d
        self.one_plus_nm2_d = IV_ONE + self.n_m2_over_d
        self.neg2_a2 = -IV_TWO * iv_sqr(a)

    def eval(self, Ml_hi: IV, wallis_fac: IV, l_hi_iv) -> IV:
        b1 = self.inv_4d + self.one_plus_nm2_d * Ml_hi
        if l_hi_iv is None:
            rho = b1
        else:
            e_tail = iv_exp(self.neg2_a2 / l_hi_iv)
            b2 = Ml_hi * (IV_ONE + e_tail) + (wallis_fac * self.inv_4d) * e_tail
            rho = b1 if b1.hi <= b2.hi else b2
        return self.pref * rho


class NestedTerm:
    __slots__ = ("pref", "m12_list", "K_cap", "f_head_1", "jumps", "tails")

    def __init__(
        self,
        v1: int,
        G1_list: list[int],
        v2_list: list[int],
        G2_list: list[int],
        e_iv: IV,
        Xo: int,
        Hpk: int,
        Xl_map: dict,
        Xd_map: dict,
    ):
        _, W1, _, _, _, B1 = iv_dims(v1, Xo, Xl_map, Xd_map)
        N1 = B1 + IV.from_int(Hpk)
        d1_list = [IV_LAM * (IV.from_int(G1_j) - W1) for G1_j in G1_list]
        for d1 in d1_list:
            assert d1.lo > N1.hi, "d1 <= N1"
        # Parentheses preserved: rho multiplies ENTIRE bracket (4 * QPACK * N1 + GAMMA_PK)!
        self.pref = e_iv * (IV_4_QPACK * N1 + IV_GAMMA_PK)

        m12_list = []
        tails = []
        for G1_j, v2_j, G2_j in zip(G1_list, v2_list, G2_list):
            _, W2, _, _, _, B2 = iv_dims(v2_j, Xo, Xl_map, Xd_map)
            A2 = IV.from_int(G2_j) - W2
            assert A2.lo > 0
            N2 = B2 + IV.from_int(Hpk)
            d2 = IV_LAM * A2
            assert N2.hi < d2.lo
            m12 = iv_m12_exclusion(v1, G1_j, v2_j, Xo, Xl_map, Xd_map)
            m12_list.append(m12)
            if m12 == 0:
                continue
            a2 = d2 - N2 + IV_ONE
            assert a2.lo > 0
            tails.append((
                IV.from_int(m12),
                IV_ONE / (IV_FOUR * d2),
                (N2 - IV_TWO) / d2,
                -IV_TWO * iv_sqr(a2),
            ))
        self.m12_list = m12_list
        self.tails = tails
        self.K_cap = sum(m12_list)

        if self.K_cap == 0:
            self.f_head_1 = 0
            self.jumps = []
            return

        # Fix 3: Pure exact integer f_head_exact (ZERO float casts!)
        d1_lo_ints = [d.lo for d in d1_list]
        N1_hi_int = N1.hi

        def f_head_exact(k: int) -> int:
            num = (k - 2) * SCALE + N1_hi_int
            a0 = 1 + (num // d1_lo_ints[0]) if num >= 0 else 1
            s_val = 0
            for j, m12 in enumerate(m12_list):
                if m12 == 0:
                    continue
                aj = 1 + (num // d1_lo_ints[j]) if num >= 0 else 1
                s_val += m12 if aj > m12 else aj
            return a0 if a0 < s_val else s_val

        # Exact earliest integer jump points:
        # num >= q * d1_lo <=> (k - 2) * SCALE + N1_hi >= q * d1_lo
        # <=> k >= div_ceil(q * d1_lo - N1_hi, SCALE) + 2
        jump_ks = set()
        for q in range(1, self.K_cap):
            k0 = div_ceil(q * d1_lo_ints[0] - N1_hi_int, SCALE) + 2
            for dk in (-1, 0, 1):
                if k0 + dk >= 2:
                    jump_ks.add(k0 + dk)
        for j, m12 in enumerate(m12_list):
            for q in range(1, m12):
                k0 = div_ceil(q * d1_lo_ints[j] - N1_hi_int, SCALE) + 2
                for dk in (-1, 0, 1):
                    if k0 + dk >= 2:
                        jump_ks.add(k0 + dk)

        prev = f_head_exact(1)
        self.f_head_1 = prev
        jumps = []
        for k in sorted(jump_ks):
            cur = f_head_exact(k)
            if cur > prev:
                # ASSERT THIS IS THE EXACT EARLIEST INTEGER FOR THIS JUMP!
                assert f_head_exact(k - 1) == prev, f"Missed earlier jump before k={k}"
                jumps.append((IV.from_int(cur - prev), IV.from_int(-2 * (k - 1) ** 2)))
                prev = cur
        assert prev == self.K_cap, f"Missed jump in f_head_exact: prev={prev} != K_cap={self.K_cap}"
        self.jumps = jumps

    def eval(self, Ml_hi: IV, wallis_fac: IV, l_hi_iv) -> IV:
        if self.K_cap == 0:
            return IV_ZERO
        tail_sum = IV_ZERO
        for iv_m12, inv_4d2, nm2_d2, neg2_a2 in self.tails:
            if l_hi_iv is None:
                tail_sum = tail_sum + iv_m12 * (inv_4d2 + nm2_d2 * Ml_hi)
            else:
                e2 = iv_exp(neg2_a2 / l_hi_iv)
                t1_sh = iv_m12 * (inv_4d2 + nm2_d2 * Ml_hi * e2)
                t2 = iv_m12 * (Ml_hi + wallis_fac * inv_4d2) * e2
                tail_sum = tail_sum + (t1_sh if t1_sh.hi <= t2.hi else t2)
        if l_hi_iv is None:
            head = IV.from_int(self.K_cap)
        else:
            head = IV.from_int(self.f_head_1)
            for iv_dk, neg2_km1_sq in self.jumps:
                head = head + iv_dk * iv_exp(neg2_km1_sq / l_hi_iv)
        return self.pref * (Ml_hi * head + tail_sum)


class TripleTerm:
    __slots__ = ("pref", "K_cap", "head_neg2_args", "head_const_1s", "tails")

    def __init__(
        self,
        v1: int,
        G1: int,
        v2: int,
        G2_list: list[int],
        v3_list: list[int],
        G3_list: list[int],
        e_iv: IV,
        Xo: int,
        Hpk: int,
        Xl_map: dict,
        Xd_map: dict,
    ):
        _, W1, _, _, _, B1 = iv_dims(v1, Xo, Xl_map, Xd_map)
        N1 = B1 + IV.from_int(Hpk)
        d1 = IV_LAM * (IV.from_int(G1) - W1)
        assert d1.lo > N1.hi
        m12 = iv_m12_exclusion(v1, G1, v2, Xo, Xl_map, Xd_map)
        # Parentheses preserved: rho multiplies ENTIRE bracket (4 * QPACK * N1 + GAMMA_PK)!
        self.pref = e_iv * (IV_4_QPACK * N1 + IV_GAMMA_PK)

        if m12 == 0:
            self.K_cap = 0
            self.tails = []
            self.head_const_1s = 0
            self.head_neg2_args = []
            return

        K_cap = 0
        tails = []
        for G2_k, v3_k, G3_k in zip(G2_list, v3_list, G3_list):
            _, W3, _, _, _, B3 = iv_dims(v3_k, Xo, Xl_map, Xd_map)
            A3 = IV.from_int(G3_k) - W3
            assert A3.lo > 0
            N3 = B3 + IV.from_int(Hpk)
            d3 = IV_LAM * A3
            assert N3.hi < d3.lo
            m23 = iv_m12_exclusion(v2, G2_k, v3_k, Xo, Xl_map, Xd_map)
            m13 = m12 * m23
            K_cap += m13
            if m13 == 0:
                continue
            a3 = d3 - N3 + IV_ONE
            assert a3.lo > 0
            tails.append((
                IV.from_int(m13),
                IV_ONE / (IV_FOUR * d3),
                (N3 - IV_TWO) / d3,
                -IV_TWO * iv_sqr(a3),
            ))
        self.K_cap = K_cap
        self.tails = tails
        const_1s = 1
        head_neg2_args = []
        for q in range(1, K_cap):
            arg = IV.from_int(q) * d1 - N1 + IV_ONE
            if arg.lo <= 0:
                const_1s += 1
            else:
                arg_lo_pt = IV(arg.lo, arg.lo)
                head_neg2_args.append(-IV_TWO * iv_sqr(arg_lo_pt))
        self.head_const_1s = const_1s
        self.head_neg2_args = head_neg2_args

    def eval(self, Ml_hi: IV, wallis_fac: IV, l_hi_iv) -> IV:
        if self.K_cap == 0:
            return IV_ZERO
        tail_sum = IV_ZERO
        for iv_m13, inv_4d3, nm2_d3, neg2_a3 in self.tails:
            if l_hi_iv is None:
                tail_sum = tail_sum + iv_m13 * (inv_4d3 + nm2_d3 * Ml_hi)
            else:
                e3 = iv_exp(neg2_a3 / l_hi_iv)
                t1_sh = iv_m13 * (inv_4d3 + nm2_d3 * Ml_hi * e3)
                t2 = iv_m13 * (Ml_hi + wallis_fac * inv_4d3) * e3
                tail_sum = tail_sum + (t1_sh if t1_sh.hi <= t2.hi else t2)
        if l_hi_iv is None:
            head = IV.from_int(self.K_cap)
        else:
            head = IV.from_int(self.head_const_1s)
            for neg2_arg_sq in self.head_neg2_args:
                head = head + iv_exp(neg2_arg_sq / l_hi_iv)
        return self.pref * (Ml_hi * head + tail_sum)


# ==============================================================================
# LEMMA 13.25 VERIFIERS (REGIME 2 AT 794/1000 AND REGIME 3 AT 317/400)
# ==============================================================================
def verify_lemma_13_25_794(P_max: int, A_frac: Fraction, D_bad_cand: int) -> IV:
    """
    Verify m^A * P_{p,omega}(Bad_m^p) < 1/8000 for ALL m >= D_bad_cand when
    adv_frac = 794/1000 (split delta_adv > 1/1320 + 1/1320).
    """
    A_iv = IV.from_frac(A_frac)
    lhs_frac = IV_GAMMA_MAX / IV_FOUR + IV.from_frac(Fraction(2, 1320))
    assert lhs_frac.hi < IV.from_frac(Fraction(794, 1000)).lo
    m_iv = IV.from_int(D_bad_cand)
    C1 = IV_TWO * IV_GAMMA_MAX * IV.from_int(1320 * 1320)
    assert C1.hi < IV.from_int(11050000).lo
    assert m_iv.lo > (A_iv * C1).hi, "Tail 1 not decreasing"
    assert IV.from_int(1320 * 256).hi < C1.lo
    t1 = IV_SIX * iv_exp(A_iv * iv_log(m_iv) - m_iv / C1)
    C2 = IV.from_int(16 * 1320)
    assert m_iv.lo > (A_iv * C2).hi, "Tail 2 not decreasing"
    t2 = iv_exp(A_iv * iv_log(m_iv) + IV.from_int(P_max) * IV_LOG_5_4 - m_iv / C2)
    tot = t1 + t2
    assert tot.hi < IV_INV_8000.lo, "Lemma 13.25 (794/1000) failed"
    return tot


def verify_lemma_13_25_b_R3(P_max: int, D_bad_cand: int) -> dict:
    """
    Fix 4: Explicit Lemma 13.25 verification for b-R3 (adv_frac = 317/400, D_bad < 2^43)
    using actual A_b = 17/10, plus certified audit witness that Lau's coarse A <= 5/2 fails.
    """
    # Verify split: gamma_max/4 + 2/200000 + 1/200000 < 317/400
    assert (IV_GAMMA_MAX / IV_FOUR + IV.from_frac(Fraction(3, 200000))).hi < IV.from_frac(Fraction(317, 400)).lo
    # Verify Lemma 10.14 exponent denominator: 2 * gamma_max * 10^10 < 2^36 and 256*100000 < 2^36
    assert (IV_TWO * IV_GAMMA_MAX * IV.from_int(10**10)).hi < IV.from_int(1 << 36).lo
    assert 256 * 100000 < (1 << 36)
    m_iv = IV.from_int(D_bad_cand)
    C1 = IV.from_int(1 << 36)
    C2 = IV.from_int(3200000)
    # Monotonicity of m^A_b * exp(-m / C) for all m >= D_bad_cand
    assert m_iv.lo > (IV_A_B * C1).hi
    assert m_iv.lo > (IV_A_B * C2).hi
    log_m = iv_log(m_iv)
    t1_17 = IV_SIX * iv_exp(IV_A_B * log_m - m_iv / C1)
    t2_17 = iv_exp(IV_A_B * log_m + IV.from_frac(Fraction(P_max, 2)) - m_iv / C2)
    tot_17 = t1_17 + t2_17
    assert tot_17.hi < IV_INV_8000.lo, "Lemma 13.25 with A_b=17/10 failed for b-R3"
    # Audit check: confirm Lau's coarse A <= 5/2 bound exceeds 1/8000 at this D_bad < 2^43
    t1_52 = IV_SIX * iv_exp(IV.from_frac(Fraction(5, 2)) * log_m - m_iv / C1)
    assert t1_52.lo > IV_INV_8000.hi, "Expected coarse A=5/2 bound to exceed 1/8000 at D_bad < 2^43"
    return {
        "actual_Ab_17_10_tail_upper": tot_17.fmt_sci_hi(4),
        "actual_Ab_17_10_lt_1_8000": True,
        "coarse_A_5_2_tail_lower_6dp": t1_52.fmt_lo(6),
        "coarse_A_5_2_fails_verbatim_at_D_bad_lt_2p43": True,
    }


# ==============================================================================
# MODULE 3: 2-STAGE INDEX b CONFIGURATIONS (b-R1, b-R2, b-R3)
# ==============================================================================
def verify_config_b(
    name: str,
    T: int,
    w_th: int,
    edges: list[int],
    K2_0: int,
    K2_list: list[int],
    R_Om_cand: int,
    Xo: int,
    Hpk: int,
    logp_l: Fraction,
    logp_d: Fraction,
    adv_frac: Fraction,
    regime: int,
) -> dict:
    Om = R_Om_cand * R_Om_cand
    b_st = iv_paid_mass_bound(IV.from_int(w_th))
    assert IV_077_POW4.hi <= b_st.lo, f"0.77^4 > b_st at w_th={w_th}"
    m_small = 4

    target_clr = Fraction(-38, 1)
    h_clr_th = compute_h_gap_int(w_th, target_clr)
    h_st = h_clr_th + T + 1
    p0 = T + 1
    v1_s = [p0 + (s - 1) * h_st for s in range(1, m_small + 1)]
    G1_max = edges[-1]
    w_tel = [
        IV.from_frac(Fraction(77, 100) ** (s - 1) - Fraction(77, 100) ** s)
        for s in range(1, m_small)
    ] + [IV.from_frac(Fraction(77, 100) ** (m_small - 1))]

    h_edges = [compute_h_gap_int(g, target_clr) for g in edges]
    v2_0_s = [
        max(p0 + m_small * h_st, v1_s[s] + h_edges[0] + T + 1) + (m_small - 1) * h_st
        for s in range(m_small)
    ]
    G2_0 = K2_0 * (v2_0_s[-1] + 1)
    h_G2_0 = compute_h_gap_int(G2_0, target_clr)

    G1_lo_list = edges[:-1]
    v2_s_lists = [
        [
            max(p0 + m_small * h_st, v1_s[s] + h_edges[j] + T + 1) + (m_small - 1) * h_st
            for j in range(1, len(edges))
        ]
        for s in range(m_small)
    ]
    G2_abs = [K2_list[j] * (v2_s_lists[-1][j] + 1) for j in range(len(G1_lo_list))]
    h_G2_abs = [compute_h_gap_int(g, target_clr) for g in G2_abs]

    P_max = max(p0 + 2 * m_small * h_st, v2_0_s[-1] + h_G2_0 + T + 1) + 1
    for j in range(len(G2_abs)):
        P_max = max(P_max, v2_s_lists[-1][j] + h_G2_abs[j] + T + 1 + 1)
        assert h_G2_abs[j] >= h_clr_th
    assert h_G2_0 >= h_clr_th

    # Fix 2: clr_mass includes u_1 = 0 for Stage-1 departures (v1_s[-1] + 1)!
    v2_max = max([v2_0_s[-1]] + v2_s_lists[-1])
    clr_mass = IV.from_int(v2_max + m_small * h_st) * verify_clr_bound(w_th, h_clr_th)
    for g, h in zip(edges, h_edges):
        clr_mass = clr_mass + IV.from_int(v1_s[-1] + 1) * verify_clr_bound(g, h)
    clr_mass = clr_mass + IV.from_int(v2_0_s[-1]) * verify_clr_bound(G2_0, h_G2_0)
    for j, (g, h) in enumerate(zip(G2_abs, h_G2_abs)):
        clr_mass = clr_mass + IV.from_int(v2_s_lists[-1][j]) * verify_clr_bound(g, h)

    all_vs = sorted(set(v1_s) | set(v2_0_s) | {v for lst in v2_s_lists for v in lst})
    Xl_map: dict[int, int] = {}
    Xd_map: dict[int, int] = {}
    dev_mass = IV_ZERO
    prev_xl, prev_xd = 0, 0
    for v in all_vs:
        xl = max(prev_xl, compute_xl_int(v, logp_l))
        xd = max(prev_xd, compute_xd_int(v, logp_d))
        Xl_map[v] = xl
        Xd_map[v] = xd
        prev_xl, prev_xd = xl, xd
        dev_mass = dev_mass + verify_xl_bound(v, xl) + verify_xd_bound(v, xd)

    # Verify Lemma 13.15(1) at largest horizon v_top and omega = Om
    v_top = all_vs[-1]
    Xl_top, W_top, Xd_top, _, _, _ = iv_dims(v_top, Xo, Xl_map, Xd_map)
    iv_Om = IV.from_int(Om)
    lhs_1315 = iv_Om / IV.from_int(32) + Xd_top + Xl_top * IV_QUARTER + IV_LAM * W_top + IV_ONE
    rhs_1315 = iv_Om * IV_LAM0
    assert lhs_1315.hi <= rhs_1315.lo, "Lemma 13.15(1) failed"

    # Precompute packing terms (checking all Lemma 13.15(2), m12, and exact integer f_head jumps)
    b_u = iv_paid_mass_bound(IV.from_int(G1_lo_list[0]))
    s1_terms = [SingleTerm(v1_s[s], G1_max, w_tel[s], Xo, Hpk, Xl_map, Xd_map) for s in range(m_small)]
    b0_terms = [SingleTerm(v2_0_s[s], G2_0, b_st * w_tel[s], Xo, Hpk, Xl_map, Xd_map) for s in range(m_small)]
    u_terms = [
        NestedTerm(v1_s[s], G1_lo_list, v2_s_lists[s], G2_abs, b_u * w_tel[s], Xo, Hpk, Xl_map, Xd_map)
        for s in range(m_small)
    ]

    Uo = IV.from_frac(9 * (Fraction(25, 27) ** Xo))
    Hpk_tail = IV.from_frac(Fraction(11, 16) ** Hpk + Fraction(2161, 1 << 127))
    delta_adv = IV.from_frac(adv_frac) - IV_GAMMA_MAX * IV_QUARTER
    assert delta_adv.lo > 0
    b_st_sq = iv_sqr(b_st)
    dev_plus_clr = dev_mass + clr_mass
    z_T = IV_Z * IV.from_int(T)

    def eval_budget_box(gamma_hi_iv: IV, om_lo_iv: IV, om_hi_iv) -> IV:
        l_lo = om_lo_iv - IV_127
        # Fix 1: l_hi = om_hi_iv (NOT om_hi_iv - 127!)
        l_hi = None if om_hi_iv is None else om_hi_iv
        Ml_hi = IV_ONE / iv_sqrt(IV_TWO * IV_PI * (l_lo - IV_HALF))
        wallis_fac = iv_sqrt(l_lo / (l_lo - IV_HALF))

        pack_sum = IV_ZERO
        for term in s1_terms:
            pack_sum = pack_sum + term.eval(Ml_hi, wallis_fac, l_hi)
        for term in b0_terms:
            pack_sum = pack_sum + term.eval(Ml_hi, wallis_fac, l_hi)
        for term in u_terms:
            pack_sum = pack_sum + term.eval(Ml_hi, wallis_fac, l_hi)

        qmass_om = iv_paid_mass_bound(om_lo_iv)
        rem = IV_ONE - gamma_hi_iv * IV_QUARTER - delta_adv
        assert rem.lo > 0
        neg_log_rem = -iv_log(rem)
        ccont = iv_exp(IV_A_B * neg_log_rem)
        xW = z_T - IV_A_B * neg_log_rem
        assert xW.lo > 0
        PW = IV_ONE
        xw_pow = IV_ONE
        for j in range(1, 21):
            xw_pow = xw_pow * xW
            PW = PW + xw_pow * IV_INV_FAC[j]
        inv_PW = IV_ONE / PW
        coef = ccont - inv_PW
        assert coef.lo > 0
        base = IV_INV_8000 + qmass_om * inv_PW
        E_tot = (
            pack_sum
            + qmass_om * b_st_sq
            + Uo
            + Hpk_tail
            + IV_148 / om_lo_iv
            + IV_SIX * iv_exp(-om_lo_iv / IV_8192)
            + qmass_om * dev_plus_clr
        )
        assert E_tot.hi < qmass_om.lo, "Monotonicity in gamma requires E_tot < qmass"
        return base + coef * E_tot

    # ZONE 1: omega in [Om, (gamma_max / 2) * Om], gamma <= 2 * omega / Om
    om_eff = (IV_GAMMA_MAX * IV_HALF) * iv_Om
    max_z1_hi = 0
    N_z1 = 80
    iv_Nz1 = IV.from_int(N_z1)
    span_z1 = om_eff - iv_Om
    last_wb_hi = 0
    for k in range(N_z1):
        w_a = iv_Om + span_z1 * IV.from_int(k) / iv_Nz1
        w_b = iv_Om + span_z1 * IV.from_int(k + 1) / iv_Nz1
        g_hi = IV_TWO * w_b / iv_Om
        if g_hi.hi > IV_GAMMA_MAX.hi:
            g_hi = IV_GAMMA_MAX
        B_box = eval_budget_box(g_hi, w_a, w_b)
        assert B_box.hi < SCALE, f"{name} Zone 1 failed at box {k}"
        if B_box.hi > max_z1_hi:
            max_z1_hi = B_box.hi
        last_wb_hi = w_b.hi

    # ZONE 2a: omega in [om_eff.lo, ~1.8e4 * om_eff] (250 geometric boxes of ratio 104/100)
    max_z2a_hi = 0
    cur_w = IV(om_eff.lo, om_eff.lo)
    assert cur_w.lo <= last_wb_hi
    ratio_step = IV.from_frac(Fraction(104, 100))
    for k in range(250):
        nxt_w = cur_w * ratio_step
        B_box = eval_budget_box(IV_GAMMA_MAX, cur_w, nxt_w)
        assert B_box.hi < SCALE, f"{name} Zone 2a failed at box {k}"
        if B_box.hi > max_z2a_hi:
            max_z2a_hi = B_box.hi
        cur_w = IV(nxt_w.lo, nxt_w.lo)

    # ZONE 2b: omega in [cur_w, infinity) via strictly monotone tail bound
    B_z2b = eval_budget_box(IV_GAMMA_MAX, cur_w, None)
    assert B_z2b.hi < SCALE, f"{name} Zone 2b failed"
    max_all_hi = max(max_z1_hi, max_z2a_hi, B_z2b.hi)

    # Downstream thresholds & side conditions
    D_sc = 2 + P_max + (Om + 1) // 2
    lemma_13_25_info: dict
    if regime == 2:
        D_bad = max(5000 * P_max + 2_000_000, 1_000_000_000)
        bad_tail = verify_lemma_13_25_794(P_max, A_B, D_bad)
        D_star = max(D_sc, D_bad)
        lemma_13_25_info = {
            "mode": "794/1000",
            "tail_upper": bad_tail.fmt_sci_hi(4),
            "lt_1_8000": True,
        }
    elif regime == 3:
        D_bad = max((1 << 21) * (P_max + 64), 1 << 42)
        lemma_13_25_info = verify_lemma_13_25_b_R3(P_max, D_bad)
        lemma_13_25_info["mode"] = "317/400_with_actual_Ab_17_10"
        D_star = max(D_sc, D_bad)
    else:
        D_bad = None
        D_star = D_sc
        lemma_13_25_info = {"mode": "external_D_sc_only"}

    # Lemma 14.1-14.2 (White case) at m = D_star
    iv_Dstar = IV.from_int(D_star)
    t_m = IV_FOUR * IV_A_B * (IV_ONE + iv_log(iv_Dstar)) / iv_Dstar
    assert t_m.hi < IV_CHI_32.lo

    # Lemma 14.3 (Case 2) at m = D_star >= 2^34: 8*m^3*exp(-m/2^26) < 2^-100
    assert D_star >= (1 << 34)
    exc_143_log = iv_log(IV.from_int(8)) + IV.from_int(3) * iv_log(iv_Dstar) - iv_Dstar / IV.from_int(1 << 26)
    assert exc_143_log.hi < (IV.from_int(-100) * IV_LOG2).lo
    assert iv_exp(exc_143_log).hi < IV.from_frac(Fraction(1, 1 << 100)).lo

    # Lemma 14.5: D_star >= 2^24
    assert D_star >= (1 << 24)

    D_F = 2 * D_star + 6
    log2_BF = IV_A_B * iv_log(IV.from_frac(Fraction(15 * D_F, 2))) / IV_LOG2

    return {
        "index": "b",
        "regime": regime,
        "T": T,
        "w_th": w_th,
        "Xo": Xo,
        "Hpk": Hpk,
        "adv_frac": f"{adv_frac.numerator}/{adv_frac.denominator}",
        "edges": edges,
        "m12_s4": u_terms[-1].m12_list,
        "R_Om": R_Om_cand,
        "Om": Om,
        "P_max": P_max,
        "D_sc": D_sc,
        "D_bad": D_bad,
        "D_star": D_star,
        "D_F": D_F,
        "n_horizons": len(all_vs),
        "v1_max": v1_s[-1],
        "v2_0_max": v2_0_s[-1],
        "maxB_zone1_6dp_upper": IV(0, max_z1_hi).fmt_hi(6),
        "maxB_zone2a_6dp_upper": IV(0, max_z2a_hi).fmt_hi(6),
        "maxB_zone2b_inf_6dp_upper": B_z2b.fmt_hi(6),
        "maxB_all_6dp_upper": IV(0, max_all_hi).fmt_hi(6),
        "maxB_lt_1": True,
        "clr_mass_upper": clr_mass.fmt_sci_hi(4),
        "dev_mass_upper": dev_mass.fmt_sci_hi(4),
        "lemma_13_25": lemma_13_25_info,
        "log2_BF_enclosure_9dp": [log2_BF.fmt_lo(9), log2_BF.fmt_hi(9)],
        "log2_BF_6dp": log2_BF.fmt_nearest_certified(6),
    }


# ==============================================================================
# MODULE 4: 3-STAGE INDEX o CONFIGURATIONS (o-R1, o-R2)
# ==============================================================================
def verify_config_o(
    name: str,
    T: int,
    w_th: int,
    L0_m: int,
    rho1: Fraction,
    K1: int,
    L2_m: int,
    rho2: Fraction,
    K2: int,
    K3: int,
    R_Om_cand: int,
    Xo: int,
    Hpk: int,
    logp_l: Fraction,
    logp_d: Fraction,
    adv_frac: Fraction,
    regime: int,
) -> dict:
    Om = R_Om_cand * R_Om_cand
    b_st = iv_paid_mass_bound(IV.from_int(w_th))
    assert IV_077_POW4.hi <= b_st.lo
    m_small = 4

    target_clr = Fraction(-42, 1)
    h_clr_th = compute_h_gap_int(w_th, target_clr)
    h_st = h_clr_th + T + 1
    p0 = T + 1
    v1_s = [p0 + (s - 1) * h_st for s in range(1, m_small + 1)]
    v1 = v1_s[-1]
    w_tel = [
        IV.from_frac(Fraction(77, 100) ** (s - 1) - Fraction(77, 100) ** s)
        for s in range(1, m_small)
    ] + [IV.from_frac(Fraction(77, 100) ** (m_small - 1))]
    G1_max = K1 * (v1 + 1)
    L0 = L0_m * v1
    edges1 = [min(L0, G1_max)]
    while edges1[-1] < G1_max:
        edges1.append(min(G1_max, (edges1[-1] * rho1.numerator) // rho1.denominator))
    h_edges1 = [compute_h_gap_int(g, target_clr) for g in edges1]

    t1_0_s = [max(p0 + m_small * h_st, v1_s[s] + h_edges1[0] + T + 1) for s in range(m_small)]
    v2_0_s = [t + (m_small - 1) * h_st for t in t1_0_s]
    G2_0 = K2 * (v2_0_s[-1] + 1)

    G1_lo_list = edges1[:-1]
    v2_s_lists = [
        [
            max(p0 + m_small * h_st, v1_s[s] + h_edges1[j] + T + 1) + (m_small - 1) * h_st
            for j in range(1, len(edges1))
        ]
        for s in range(m_small)
    ]
    G2_list = [K2 * (v2_j + 1) for v2_j in v2_s_lists[-1]]

    st3_singles = []
    st3_nested2 = []
    st3_nested3 = []
    clr_pairs = []
    P_max = 0
    all_vs = set(v1_s) | set(v2_0_s) | {v for lst in v2_s_lists for v in lst}

    # Fix 2: v1 + 1 for Stage-1 departures (covers u_1 = 0 when p + x is black!)
    for g, h in zip(edges1, h_edges1):
        assert h >= h_clr_th
        clr_pairs.append((v1 + 1, g, h))

    for j in range(len(edges1)):
        if j == 0:
            v2_j = v2_0_s[-1]
            t1_j = t1_0_s[-1]
            G2_j = G2_0
            b1 = b_st
        else:
            v2_j = v2_s_lists[-1][j - 1]
            t1_j = v2_j - (m_small - 1) * h_st
            G2_j = G2_list[j - 1]
            b1 = iv_paid_mass_bound(IV.from_int(G1_lo_list[j - 1]))
        L2_0 = L2_m * v2_j
        edges2 = [min(L2_0, G2_j)]
        while edges2[-1] < G2_j:
            edges2.append(min(G2_j, (edges2[-1] * rho2.numerator) // rho2.denominator))
        h_edges2 = [compute_h_gap_int(g, target_clr) for g in edges2]
        for g, h in zip(edges2, h_edges2):
            assert h >= h_clr_th
            clr_pairs.append((v2_j, g, h))
        t2_j0 = max(t1_j + m_small * h_st, v2_j + h_edges2[0] + T + 1)
        v3_j0 = t2_j0 + (m_small - 1) * h_st
        G3_j0 = K3 * (v3_j0 + 1)
        h_G3_j0 = compute_h_gap_int(G3_j0, target_clr)
        assert h_G3_j0 >= h_clr_th
        clr_pairs.append((v3_j0, G3_j0, h_G3_j0))
        all_vs.add(v3_j0)
        P_max = max(P_max, max(t2_j0 + m_small * h_st, v3_j0 + h_G3_j0 + T + 1) + 1)
        if j == 0:
            st3_singles.append((v3_j0, G3_j0, b1 * b_st))
        else:
            st3_nested2.append((v1, [G1_lo_list[j - 1]], [v3_j0], [G3_j0], b1 * b_st))
        if len(edges2) > 1:
            G2_lo_l = edges2[:-1]
            v3_l = []
            G3_l = []
            for k in range(1, len(edges2)):
                t2_jk = max(t1_j + m_small * h_st, v2_j + h_edges2[k] + T + 1)
                v3_jk = t2_jk + (m_small - 1) * h_st
                G3_jk = K3 * (v3_jk + 1)
                h_G3_jk = compute_h_gap_int(G3_jk, target_clr)
                assert h_G3_jk >= h_clr_th
                clr_pairs.append((v3_jk, G3_jk, h_G3_jk))
                v3_l.append(v3_jk)
                G3_l.append(G3_jk)
                all_vs.add(v3_jk)
                P_max = max(P_max, max(t2_jk + m_small * h_st, v3_jk + h_G3_jk + T + 1) + 1)
            b2 = iv_paid_mass_bound(IV.from_int(G2_lo_l[0]))
            if j == 0:
                st3_nested2.append((v2_j, G2_lo_l, v3_l, G3_l, b1 * b2))
            else:
                st3_nested3.append((v1, G1_lo_list[j - 1], v2_j, G2_lo_l, v3_l, G3_l, b1 * b2))

    v_all_sorted = sorted(all_vs)
    clr_mass = IV.from_int(v_all_sorted[-1] + m_small * h_st) * verify_clr_bound(w_th, h_clr_th)
    for cnt, g, h in clr_pairs:
        clr_mass = clr_mass + IV.from_int(cnt) * verify_clr_bound(g, h)

    Xl_map: dict[int, int] = {}
    Xd_map: dict[int, int] = {}
    dev_mass = IV_ZERO
    prev_xl, prev_xd = 0, 0
    for v in v_all_sorted:
        xl = max(prev_xl, compute_xl_int(v, logp_l))
        xd = max(prev_xd, compute_xd_int(v, logp_d))
        Xl_map[v] = xl
        Xd_map[v] = xd
        prev_xl, prev_xd = xl, xd
        dev_mass = dev_mass + verify_xl_bound(v, xl) + verify_xd_bound(v, xd)

    # Verify Lemma 13.15(1) at largest horizon
    v_top = v_all_sorted[-1]
    Xl_top, W_top, Xd_top, _, _, _ = iv_dims(v_top, Xo, Xl_map, Xd_map)
    iv_Om = IV.from_int(Om)
    lhs_1315 = iv_Om / IV.from_int(32) + Xd_top + Xl_top * IV_QUARTER + IV_LAM * W_top + IV_ONE
    assert lhs_1315.hi <= (iv_Om * IV_LAM0).lo, "Lemma 13.15(1) failed for o"

    b_u = iv_paid_mass_bound(IV.from_int(G1_lo_list[0]))
    single_terms = (
        [SingleTerm(v1_s[s], G1_max, w_tel[s], Xo, Hpk, Xl_map, Xd_map) for s in range(m_small)]
        + [SingleTerm(v2_0_s[s], G2_0, b_st * w_tel[s], Xo, Hpk, Xl_map, Xd_map) for s in range(m_small)]
        + [SingleTerm(v, G, e, Xo, Hpk, Xl_map, Xd_map) for (v, G, e) in st3_singles]
    )
    nested_terms = (
        [
            NestedTerm(v1_s[s], G1_lo_list, v2_s_lists[s], G2_list, b_u * w_tel[s], Xo, Hpk, Xl_map, Xd_map)
            for s in range(m_small)
        ]
        + [
            NestedTerm(vb, Gb, v3l, G3l, e, Xo, Hpk, Xl_map, Xd_map)
            for (vb, Gb, v3l, G3l, e) in st3_nested2
        ]
    )
    triple_terms = [
        TripleTerm(v1_, G1_, v2_, G2l, v3l, G3l, e, Xo, Hpk, Xl_map, Xd_map)
        for (v1_, G1_, v2_, G2l, v3l, G3l, e) in st3_nested3
    ]

    Uo = IV.from_frac(9 * (Fraction(25, 27) ** Xo))
    Hpk_tail = IV.from_frac(Fraction(11, 16) ** Hpk + Fraction(2161, 1 << 127))
    delta_adv = IV.from_frac(adv_frac) - IV_GAMMA_MAX * IV_QUARTER
    assert delta_adv.lo > 0
    b_st_cube = iv_pow_int(b_st, 3)
    dev_plus_clr = dev_mass + clr_mass
    z_T = IV_Z * IV.from_int(T)

    def eval_budget_box(gamma_hi_iv: IV, om_lo_iv: IV, om_hi_iv) -> IV:
        l_lo = om_lo_iv - IV_127
        # Fix 1: l_hi = om_hi_iv (NOT om_hi_iv - 127!)
        l_hi = None if om_hi_iv is None else om_hi_iv
        Ml_hi = IV_ONE / iv_sqrt(IV_TWO * IV_PI * (l_lo - IV_HALF))
        wallis_fac = iv_sqrt(l_lo / (l_lo - IV_HALF))

        pack_sum = IV_ZERO
        for term in single_terms:
            pack_sum = pack_sum + term.eval(Ml_hi, wallis_fac, l_hi)
        for term in nested_terms:
            pack_sum = pack_sum + term.eval(Ml_hi, wallis_fac, l_hi)
        for term in triple_terms:
            pack_sum = pack_sum + term.eval(Ml_hi, wallis_fac, l_hi)

        qmass_om = iv_paid_mass_bound(om_lo_iv)
        rem = IV_ONE - gamma_hi_iv * IV_QUARTER - delta_adv
        assert rem.lo > 0
        neg_log_rem = -iv_log(rem)
        ccont = iv_exp(IV_A_O * neg_log_rem)
        xW = z_T - IV_A_O * neg_log_rem
        assert xW.lo > 0
        PW = IV_ONE
        xw_pow = IV_ONE
        for j in range(1, 21):
            xw_pow = xw_pow * xW
            PW = PW + xw_pow * IV_INV_FAC[j]
        inv_PW = IV_ONE / PW
        coef = ccont - inv_PW
        assert coef.lo > 0
        base = IV_INV_8000 + qmass_om * inv_PW
        E_tot = (
            pack_sum
            + qmass_om * b_st_cube
            + Uo
            + Hpk_tail
            + IV_148 / om_lo_iv
            + IV_SIX * iv_exp(-om_lo_iv / IV_8192)
            + qmass_om * dev_plus_clr
        )
        assert E_tot.hi < qmass_om.lo, "Monotonicity in gamma requires E_tot < qmass"
        return base + coef * E_tot

    om_eff = (IV_GAMMA_MAX / IV_S_O) * iv_Om
    max_z1_hi = 0
    N_z1 = 80
    iv_Nz1 = IV.from_int(N_z1)
    span_z1 = om_eff - iv_Om
    last_wb_hi = 0
    for k in range(N_z1):
        w_a = iv_Om + span_z1 * IV.from_int(k) / iv_Nz1
        w_b = iv_Om + span_z1 * IV.from_int(k + 1) / iv_Nz1
        g_hi = IV_S_O * w_b / iv_Om
        if g_hi.hi > IV_GAMMA_MAX.hi:
            g_hi = IV_GAMMA_MAX
        B_box = eval_budget_box(g_hi, w_a, w_b)
        assert B_box.hi < SCALE, f"{name} Zone 1 failed at box {k}"
        if B_box.hi > max_z1_hi:
            max_z1_hi = B_box.hi
        last_wb_hi = w_b.hi

    max_z2a_hi = 0
    cur_w = IV(om_eff.lo, om_eff.lo)
    assert cur_w.lo <= last_wb_hi
    ratio_step = IV.from_frac(Fraction(106, 100))
    for k in range(200):
        nxt_w = cur_w * ratio_step
        B_box = eval_budget_box(IV_GAMMA_MAX, cur_w, nxt_w)
        assert B_box.hi < SCALE, f"{name} Zone 2a failed at box {k}"
        if B_box.hi > max_z2a_hi:
            max_z2a_hi = B_box.hi
        cur_w = IV(nxt_w.lo, nxt_w.lo)

    B_z2b = eval_budget_box(IV_GAMMA_MAX, cur_w, None)
    assert B_z2b.hi < SCALE, f"{name} Zone 2b failed"
    max_all_hi = max(max_z1_hi, max_z2a_hi, B_z2b.hi)

    D_sc = 2 + P_max + (2 * Om + 2) // 3
    if regime == 2:
        D_bad = max(5000 * P_max + 2_000_000, 1_000_000_000)
        bad_tail = verify_lemma_13_25_794(P_max, A_O, D_bad)
        D_star = max(D_sc, D_bad)
        lemma_13_25_info = {
            "mode": "794/1000",
            "tail_upper": bad_tail.fmt_sci_hi(4),
            "lt_1_8000": True,
        }
    else:
        D_bad = None
        D_star = D_sc
        lemma_13_25_info = {"mode": "external_D_sc_only"}

    # For o, D_star >= 2^42 so Lau's unmodified Lemma 14.2, 14.3, 14.5 hold immediately!
    assert D_star >= (1 << 42)
    iv_Dstar = IV.from_int(D_star)
    t_m = IV_FOUR * IV_A_O * (IV_ONE + iv_log(iv_Dstar)) / iv_Dstar
    assert t_m.hi < IV_CHI_32.lo

    D_F = 2 * D_star + 6
    log2_BF = IV_A_O * iv_log(IV.from_frac(Fraction(15 * D_F, 2))) / IV_LOG2

    return {
        "index": "o",
        "regime": regime,
        "T": T,
        "w_th": w_th,
        "Xo": Xo,
        "Hpk": Hpk,
        "adv_frac": f"{adv_frac.numerator}/{adv_frac.denominator}",
        "edges1": edges1,
        "R_Om": R_Om_cand,
        "Om": Om,
        "P_max": P_max,
        "D_sc": D_sc,
        "D_bad": D_bad,
        "D_star": D_star,
        "D_F": D_F,
        "n_horizons": len(v_all_sorted),
        "n_triple_terms": len(triple_terms),
        "maxB_zone1_6dp_upper": IV(0, max_z1_hi).fmt_hi(6),
        "maxB_zone2a_6dp_upper": IV(0, max_z2a_hi).fmt_hi(6),
        "maxB_zone2b_inf_6dp_upper": B_z2b.fmt_hi(6),
        "maxB_all_6dp_upper": IV(0, max_all_hi).fmt_hi(6),
        "maxB_lt_1": True,
        "clr_mass_upper": clr_mass.fmt_sci_hi(4),
        "dev_mass_upper": dev_mass.fmt_sci_hi(4),
        "lemma_13_25": lemma_13_25_info,
        "log2_BF_enclosure_9dp": [log2_BF.fmt_lo(9), log2_BF.fmt_hi(9)],
        "log2_BF_6dp": log2_BF.fmt_nearest_certified(6),
    }


def certificate() -> dict:
    constants_info = verify_iv_primitives()
    lau_baseline = verify_lau_baseline()
    analytic_lemmas = verify_core_lemmas()

    configs = {
        "b-R1": verify_config_b(
            name="b-R1",
            T=108,
            w_th=1024,
            edges=[56320, 91665, 191604, 479716, 1781169],
            K2_0=4000,
            K2_list=[3000, 3000, 3000, 3000],
            R_Om_cand=307000,
            Xo=145,
            Hpk=28,
            logp_l=Fraction(-19, 2),
            logp_d=Fraction(-10, 1),
            adv_frac=Fraction(317, 400),
            regime=1,
        ),
        "b-R2": verify_config_b(
            name="b-R2",
            T=112,
            w_th=1024,
            edges=[57344, 93517, 195864, 491041, 1824431],
            K2_0=2000,
            K2_list=[800, 800, 800, 120],
            R_Om_cand=320000,
            Xo=145,
            Hpk=28,
            logp_l=Fraction(-19, 2),
            logp_d=Fraction(-10, 1),
            adv_frac=Fraction(794, 1000),
            regime=2,
        ),
        "b-R3": verify_config_b(
            name="b-R3",
            T=108,
            w_th=1024,
            edges=[56320, 91665, 191604, 479716, 1781169],
            K2_0=2000,
            K2_list=[800, 800, 800, 80],
            R_Om_cand=330000,
            Xo=145,
            Hpk=28,
            logp_l=Fraction(-19, 2),
            logp_d=Fraction(-10, 1),
            adv_frac=Fraction(317, 400),
            regime=3,
        ),
        "o-R1": verify_config_o(
            name="o-R1",
            T=150,
            w_th=1250,
            L0_m=55,
            rho1=Fraction(5, 2),
            K1=3000,
            L2_m=35,
            rho2=Fraction(5, 2),
            K2=1000,
            K3=400,
            R_Om_cand=3420000,
            Xo=160,
            Hpk=30,
            logp_l=Fraction(-10, 1),
            logp_d=Fraction(-21, 2),
            adv_frac=Fraction(317, 400),
            regime=1,
        ),
        "o-R2": verify_config_o(
            name="o-R2",
            T=150,
            w_th=1250,
            L0_m=55,
            rho1=Fraction(5, 2),
            K1=3000,
            L2_m=35,
            rho2=Fraction(5, 2),
            K2=1000,
            K3=400,
            R_Om_cand=3580000,
            Xo=160,
            Hpk=30,
            logp_l=Fraction(-10, 1),
            logp_d=Fraction(-21, 2),
            adv_frac=Fraction(794, 1000),
            regime=2,
        ),
    }

    # Explicit headline assertions
    assert configs["b-R1"]["log2_BF_6dp"] == "66.918264"
    assert configs["b-R2"]["log2_BF_6dp"] == "67.120063"
    assert configs["b-R3"]["log2_BF_6dp"] == "78.562879"
    assert configs["o-R1"]["log2_BF_6dp"] == "99.041642"
    assert configs["o-R2"]["log2_BF_6dp"] == "99.321210"
    assert all(cfg["maxB_lt_1"] for cfg in configs.values())

    return {
        "schema": "collatz-b5-triangle-exclusion-nested-union-v1",
        "arithmetic": {
            "stdlib_only": True,
            "precision_bits": PREC,
            "working_precision_bits": QPREC,
            "float_casts_in_script": 0,
            "sections_9_to_12_unchanged": True,
            "audited_fixes_applied": [
                "Fix 1: l_hi = om_hi (not om_hi - 127) while keeping l_lo = om_lo - 127 in M_l and sqrt(l_lo/(l_lo - 1/2))",
                "Fix 2: clr_mass uses v1 + 1 (not v1) for Stage-1 departures to cover u_1 = 0 when p + x is black",
                "Fix 3: zero float() casts anywhere; exact integer floor/ceil and exact integer f_head with earliest-jump assertion f_head(k-1) == prev and prev == K_cap",
                "Fix 4: explicit Lemma 13.25 verification for b-R3 using actual A_b = 17/10 (and check that coarse A <= 5/2 fails at D_bad < 2^43)",
                "Parentheses preserved: packing factor rho multiplies entire bracket (4 * QPACK * N + GAMMA_PK)",
            ],
            "constants_enclosure_30dp": constants_info,
        },
        "lau_baseline": lau_baseline,
        "analytic_lemmas": analytic_lemmas,
        "configs": configs,
        "headline": {
            "lau_b_log2_BF_6dp": lau_baseline["b"]["log2_BF_6dp"],
            "lau_o_log2_BF_6dp": lau_baseline["o"]["log2_BF_6dp"],
            "b_R1_log2_BF_6dp": configs["b-R1"]["log2_BF_6dp"],
            "b_R2_end_to_end_log2_BF_6dp": configs["b-R2"]["log2_BF_6dp"],
            "b_R3_log2_BF_6dp": configs["b-R3"]["log2_BF_6dp"],
            "o_R1_log2_BF_6dp": configs["o-R1"]["log2_BF_6dp"],
            "o_R2_end_to_end_log2_BF_6dp": configs["o-R2"]["log2_BF_6dp"],
            "all_configs_maxB_lt_1": True,
            "all_checks_passed": True,
        },
    }


def main() -> None:
    print(json.dumps(certificate(), indent=2))


if __name__ == "__main__":
    main()
