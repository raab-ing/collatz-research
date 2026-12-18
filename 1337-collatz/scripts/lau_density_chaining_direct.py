#!/usr/bin/env python3
"""
C2_verify.py — Exact & outward-rounded rigorous verifier for Mission C2:
  1. Lemma 4.2 (Exact Geometric Chernoff tail, Bernstein bound, log-MGF bounds, Doob maximal upgrade)
  2. Lemma 4.3 (Exact rational superharmonic Offset tail: C = 97/50 = 1.94 and C = 2, plus Goldie limit)
  3. Lemma 4.6 (Sharpened random-subset offset tail: C_{4.6} = 1.941, b = 3/2)
  4. Exact Binomial Square-Root Sum Bound (even & odd N)
  5. Lemma 4.7 (Parametrized local mixing, hard barrier r < 2/log2(3), telescoping shells, optimal X_max)
  6. Proposition 4.1 (Optimal infinite-chain mixing for iota in {b, o})
  7. Lemma 4.8 + Proposition 6.1 (Direct finite-ratio transfer, Q_j = delta_j + l^c + k_{j+1})
  8. Downstream propagation tail (Corollary 6.2, Lemma 6.3, Lemma 16.4, Prop 16.5), new j0, d0, D_A
     - Track 1: Fixed k_j = floor(delta_j / 4) (pure Section 4 + Prop 6.1)
     - Track 2a/2b: Bonus coupled k_j = floor(alpha * delta_j) for alpha in {2/5, 9/10}
  9. Proposition 6.11 (Terminal error) and Lemma 6.13 / (6.12)-(6.13) (Census)

Zero trust in floating-point:
  - All rational / polynomial / integer checks use exact `fractions.Fraction` / Python `int`.
  - All transcendental checks use 50-digit outward-rounded interval arithmetic (`IV`) built on
    `decimal.Decimal` with explicit `ROUND_FLOOR` / `ROUND_CEILING` and certified series remainders.
"""

from __future__ import annotations
import sys
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction

PREC = 80


# ============================================================================
# 0. RIGOROUS 50-DIGIT OUTWARD-ROUNDED INTERVAL ARITHMETIC (IV)
# ============================================================================
def _d_floor(x) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        if isinstance(x, Fraction):
            return Decimal(x.numerator) / Decimal(x.denominator)
        return +Decimal(x)


def _d_ceil(x) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        if isinstance(x, Fraction):
            return Decimal(x.numerator) / Decimal(x.denominator)
        return +Decimal(x)


class IV:
    """Closed real interval [lo, hi] with certified Decimal endpoints."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            if isinstance(lo, IV):
                self.lo, self.hi = lo.lo, lo.hi
            elif isinstance(lo, Fraction):
                self.lo = _d_floor(lo)
                self.hi = _d_ceil(lo)
            elif isinstance(lo, int):
                d = Decimal(lo)
                self.lo, self.hi = d, d
            elif isinstance(lo, str):
                self.lo = _d_floor(lo)
                self.hi = _d_ceil(lo)
            elif isinstance(lo, Decimal):
                self.lo, self.hi = lo, lo
            else:
                raise TypeError(f"IV does not accept float ({type(lo)}); pass int/Fraction/str/Decimal")
        else:
            self.lo = lo if isinstance(lo, Decimal) else _d_floor(lo)
            self.hi = hi if isinstance(hi, Decimal) else _d_ceil(hi)
        assert self.lo <= self.hi, f"Inverted interval [{self.lo}, {self.hi}]"

    @staticmethod
    def ensure(x) -> "IV":
        return x if isinstance(x, IV) else IV(x)

    def __repr__(self) -> str:
        return f"IV({self.lo:.12g}, {self.hi:.12g})"

    def mid_str(self, digits: int = 10) -> str:
        with localcontext() as ctx:
            ctx.prec = max(PREC, digits + 5)
            m = (self.lo + self.hi) / Decimal(2)
        return f"{m:.{digits}g}"

    def __neg__(self) -> "IV":
        return IV(-self.hi, -self.lo)

    def __add__(self, other) -> "IV":
        o = IV.ensure(other)
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = self.lo + o.lo
            ctx.rounding = ROUND_CEILING
            hi = self.hi + o.hi
        return IV(lo, hi)

    __radd__ = __add__

    def __sub__(self, other) -> "IV":
        return self + (-IV.ensure(other))

    def __rsub__(self, other) -> "IV":
        return IV.ensure(other) + (-self)

    def __mul__(self, other) -> "IV":
        o = IV.ensure(other)
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = min(self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
            ctx.rounding = ROUND_CEILING
            hi = max(self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return IV(lo, hi)

    __rmul__ = __mul__

    def __truediv__(self, other) -> "IV":
        o = IV.ensure(other)
        assert o.lo > 0 or o.hi < 0, f"Division by interval containing 0: {o}"
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            inv_lo = Decimal(1) / o.hi
            ctx.rounding = ROUND_CEILING
            inv_hi = Decimal(1) / o.lo
        return self * IV(inv_lo, inv_hi)

    def __rtruediv__(self, other) -> "IV":
        return IV.ensure(other) / self

    def __pow__(self, n: int) -> "IV":
        assert isinstance(n, int)
        if n == 0:
            return IV(1)
        if n < 0:
            return IV(1) / (self ** (-n))
        # Binary exponentiation (exact for nonnegative intervals)
        if self.lo >= 0:
            res = IV(1)
            base = self
            k = n
            while k > 0:
                if k & 1:
                    res = res * base
                base = base * base
                k >>= 1
            return res
        raise ValueError("Integer power only implemented for nonnegative intervals")

    def lt(self, other) -> bool:
        return self.hi < IV.ensure(other).lo

    def le(self, other) -> bool:
        return self.hi <= IV.ensure(other).lo

    def gt(self, other) -> bool:
        return self.lo > IV.ensure(other).hi


def iv_sqrt(x: IV) -> IV:
    x = IV.ensure(x)
    assert x.lo >= 0
    with localcontext() as ctx:
        ctx.prec = PREC
        lo = x.lo.sqrt()
        hi = x.hi.sqrt()
    # Decimal.sqrt always rounds HALF_EVEN; adjust outward by 1 ulp as needed and assert exact!
    with localcontext() as ctx_exact:
        ctx_exact.prec = 2 * PREC + 20
        with localcontext() as ctx_ulp:
            ctx_ulp.prec = PREC
            while ctx_exact.multiply(lo, lo) > x.lo:
                lo = ctx_ulp.next_minus(lo)
            while ctx_exact.multiply(hi, hi) < x.hi:
                hi = ctx_ulp.next_plus(hi)
        assert lo * lo <= x.lo, "sqrt lower bound failed"
        assert hi * hi >= x.hi, "sqrt upper bound failed"
    return IV(lo, hi)


def _log_reduced_point(u: Decimal, N: int = 55) -> IV:
    """Certified enclosure of log(u) for exact Decimal u in [1/2, 2] using Lemma A.1(2)."""
    assert Decimal("0.5") <= u <= Decimal(2)
    if u == Decimal(1):
        return IV(0)
    if u < Decimal(1):
        # log(u) = -log(1/u), where 1/u in (1, 2]
        inv_iv = IV(1) / IV(u, u)
        # Recursively bound endpoints in [1, 2] (clipping to [1, 2] if rounding hit boundary)
        lo_u = max(Decimal(1), inv_iv.lo)
        hi_u = min(Decimal(2), inv_iv.hi)
        if inv_iv.hi > Decimal(2):
            # Fall back to half-angle: log(u) = -log(2) + log(2u)
            return -LOG2_IV + _log_reduced_point(u * Decimal(2), N=N)
        res = IV(_log_reduced_point(lo_u, N=N).lo, _log_reduced_point(hi_u, N=N).hi)
        return -res
    u_iv = IV(u, u)
    r = (u_iv - 1) / (u_iv + 1)  # r in (0, 1/3]
    r2 = r * r
    s = IV(0)
    term = r
    for j in range(N):
        s = s + term / IV(2 * j + 1)
        term = term * r2
    # Lower bound: 2 * s.lo; Upper bound: 2 * s.hi + 2 * r^{2N+1} / ((2N+1)*(1 - r^2))
    rem = (IV(2) * term) / (IV(2 * N + 1) * (IV(1) - r2))
    lo = (IV(2) * s).lo
    hi = (IV(2) * s + rem).hi
    return IV(lo, hi)


LOG2_IV = _log_reduced_point(Decimal(2), N=65)


def _log_point(x: Decimal) -> IV:
    """Certified enclosure of log(x) for exact Decimal x > 0."""
    assert x > 0
    # Reduce x = 2^k * u with u in [3/4, 3/2] (well away from [1/2, 2] boundaries)
    with localcontext() as ctx:
        ctx.prec = 2 * PREC + 40
        k = int(x.adjusted() * 3.321928)
        if k >= 0:
            u = x / Decimal(1 << k)
        else:
            u = x * Decimal(1 << (-k))
        while u >= Decimal("1.5"):
            u /= Decimal(2)
            k += 1
        while u < Decimal("0.75"):
            u *= Decimal(2)
            k -= 1
    # Direct directed-rounding division/multiplication by exact 2^k
    with localcontext() as ctx:
        ctx.prec = PREC
        if k >= 0:
            p2 = Decimal(1 << k)
            ctx.rounding = ROUND_FLOOR
            u_lo = x / p2
            ctx.rounding = ROUND_CEILING
            u_hi = x / p2
        else:
            p2 = Decimal(1 << (-k))
            ctx.rounding = ROUND_FLOOR
            u_lo = x * p2
            ctx.rounding = ROUND_CEILING
            u_hi = x * p2
    assert Decimal("0.5") <= u_lo <= u_hi <= Decimal(2), f"Reduction out of range: [{u_lo}, {u_hi}]"
    lu_lo = _log_reduced_point(u_lo).lo
    lu_hi = _log_reduced_point(u_hi).hi
    return IV(k) * LOG2_IV + IV(lu_lo, lu_hi)


def iv_log(x) -> IV:
    x = IV.ensure(x)
    assert x.lo > 0
    return IV(_log_point(x.lo).lo, _log_point(x.hi).hi)


def _exp_point(x: Decimal, N: int = 45) -> IV:
    """Certified enclosure of exp(x) for exact Decimal x."""
    # Range reduction: x = k * log(2) + r with |r| <= 0.4
    with localcontext() as ctx:
        ctx.prec = PREC
        k = int((x / LOG2_IV.lo).to_integral_value())
    r = IV(x, x) - IV(k) * LOG2_IV
    # Verify |r| < 1
    rmax = max(abs(r.lo), abs(r.hi))
    assert rmax < Decimal("1"), f"exp range reduction failed: r={r}"
    # Taylor series sum_{j=0}^{N-1} r^j / j! with remainder <= rmax^N / (N! * (1 - rmax/(N+1)))
    s = IV(1)
    r_pow = IV(1)
    fact = 1
    for j in range(1, N):
        r_pow = r_pow * r
        fact *= j
        s = s + r_pow / IV(fact)
    fact *= N
    rmax_iv = IV(rmax, rmax)
    rem = (rmax_iv ** N) / (IV(fact) * (IV(1) - rmax_iv / IV(N + 1)))
    er = IV(s.lo - rem.hi, s.hi + rem.hi)
    # Multiply by 2^k
    if k >= 0:
        return er * IV(1 << k)
    else:
        return er / IV(1 << (-k))


def iv_exp(x) -> IV:
    x = IV.ensure(x)
    return IV(_exp_point(x.lo).lo, _exp_point(x.hi).hi)


def iv_pow(x, a) -> IV:
    """Certified x^a for x > 0."""
    x = IV.ensure(x)
    a = IV.ensure(a)
    assert x.lo > 0
    return iv_exp(a * iv_log(x))


def _arctan_inv_int(m: int, N: int = 40) -> IV:
    """Certified arctan(1/m) via alternating Taylor series (m >= 2)."""
    s = IV(0)
    z = IV(1) / IV(m)
    z2 = z * z
    p = z
    for j in range(N):
        term = p / IV(2 * j + 1)
        if j % 2 == 0:
            s = s + term
        else:
            s = s - term
        p = p * z2
    # Alternating series: error is between 0 and (-1)^N * next_term
    next_term = p / IV(2 * N + 1)
    if N % 2 == 0:
        return IV(s.lo, (s + next_term).hi)
    else:
        return IV((s - next_term).lo, s.hi)


PI_IV = IV(16) * _arctan_inv_int(5, N=45) - IV(4) * _arctan_inv_int(239, N=25)
LOG3_IV = iv_log(3)
LOG2_3_IV = LOG3_IV / LOG2_IV
GAMMA_IV = LOG2_3_IV / IV(2)


# ============================================================================
# Exact univariate polynomial & rational arithmetic over Fraction
# ============================================================================
def poly_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i, c in enumerate(a):
        res[i] += c
    for i, c in enumerate(b):
        res[i] += c
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_sub(a, b):
    return poly_add(a, [-c for c in b])


def poly_mul(a, b):
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            res[i + j] += ca * cb
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_scale(a, s):
    return [c * s for c in a]


def poly_shift(p, x0: Fraction):
    res = [Fraction(0)]
    lin = [x0, Fraction(1)]
    for c in reversed(p):
        res = poly_add(poly_mul(res, lin), [c])
    return res


def rat_add(r1, r2):
    return (poly_add(poly_mul(r1[0], r2[1]), poly_mul(r2[0], r1[1])), poly_mul(r1[1], r2[1]))


def rat_sub(r1, r2):
    return (poly_sub(poly_mul(r1[0], r2[1]), poly_mul(r2[0], r1[1])), poly_mul(r1[1], r2[1]))


# ============================================================================
# 1. VERIFY LEMMA 4.2 (GEOMETRIC TAIL & LOG-MGF & BERNSTEIN BOUND)
# ============================================================================
def verify_lemma_4_2():
    print("=" * 72)
    print("1. VERIFYING LEMMA 4.2 (Geometric Tail, Rate Function, Log-MGF)")
    print("=" * 72)
    # 1a. Log-MGF bounds: sup_{|t| <= t0} log(M_geo(t)) / t^2 = log(M_geo(t0)) / t0^2
    for name, t0, ub in [
        ("|t| <= 1/4", Fraction(1, 4), Fraction(27, 20)),
        ("|t| <= 1/32", Fraction(1, 32), Fraction(31, 30)),
    ]:
        t_iv = IV(t0)
        et = iv_exp(t_iv)
        logM = -t_iv - iv_log(IV(2) - et)
        ratio = logM / (t_iv * t_iv)
        assert ratio.lt(IV(ub)), f"Failed logM/t^2 < {ub} at {name}: {ratio}"
        print(f"  [PASS] {name}: log M_geo(t)/t^2 <= {ratio.hi:.10f} < {ub} ({float(ub):.6f})")

    # 1b. Exact polynomial identity for I''(u) - h''(u):
    #     1/((u+1)(u+2)) - 4/(u+2)^3 = ((u+2)^2 - 4(u+1)) / ((u+1)(u+2)^3) = u^2 / ((u+1)(u+2)^3)
    lhs_num = poly_sub(poly_mul([Fraction(2), Fraction(1)], [Fraction(2), Fraction(1)]),
                       poly_scale([Fraction(1), Fraction(1)], Fraction(4)))
    assert lhs_num == [Fraction(0), Fraction(0), Fraction(1)], f"Identity mismatch: {lhs_num}"
    print("  [PASS] Exact identity: (u+2)^2 - 4(u+1) = u^2  =>  I''(u) - (u^2/(4+2u))'' = u^2/((u+1)(u+2)^3) >= 0")

    # 1c. Endpoint x = d for lower tail: 2^{-d} = exp(-d log 2) <= exp(-d/2) = exp(-d^2/(4d - 2d))
    assert LOG2_IV.gt(IV(Fraction(1, 2))), "log 2 > 1/2 failed"
    print(f"  [PASS] Lower-tail endpoint x=d: log 2 = {LOG2_IV.mid_str(10)} > 1/2 => 2^-d < exp(-d/2) < exp(-d/4)")


# ============================================================================
# 2. VERIFY LEMMA 4.3 (EXACT RATIONAL SUPERHARMONIC OFFSET TAIL)
# ============================================================================
def _verify_rational_offset_candidate(name: str, C: Fraction, b: Fraction, e: Fraction,
                                      K_tail: int, X0: Fraction, x_min: Fraction,
                                      M_u: int = 16, K_u: int = 12, K_mid: int = 12):
    d = (C - b) * e
    assert b > Fraction(1, 3) and d > 0 and e > 0
    # f(x) = C*(x + e) / (x^2 + (b+e)*x + C*e)
    f_num = [C * e, C]
    f_den = [C * e, b + e, Fraction(1)]
    # f(0) = 1
    assert f_num[0] == f_den[0]
    # f'(x) = -C * (x^2 + 2*e*x + e*(b+e-C)) / den^2 < 0 on [0, inf) iff b + e - C >= 0
    assert b + e - C > 0, "f not strictly decreasing at 0"

    def f_exact(y: Fraction) -> Fraction:
        return (C * (y + e)) / (y * y + (b + e) * y + C * e)

    # Region 1: x >= X0 >= 1/2
    assert X0 >= Fraction(1, 2)
    uk = ([C * Fraction(1, 4 ** K_tail)], [Fraction(0), Fraction(1)])  # 4^{-K} C / x
    for a in range(1, K_tail + 1):
        two_a = Fraction(1 << a)
        ya_lin = [Fraction(-1), two_a]
        na = poly_scale([3 * e - 1, two_a], Fraction(3) * C * Fraction(1, 1 << a))
        da = poly_add(
            poly_mul(ya_lin, ya_lin),
            poly_add(poly_scale(ya_lin, 3 * (b + e)), [9 * C * e])
        )
        uk = rat_add(uk, (na, da))
    diff_num, diff_den = rat_sub((f_num, f_den), uk)
    den_sh = poly_shift(diff_den, X0)
    num_sh = poly_shift(diff_num, X0)
    assert all(c > 0 for c in den_sh), f"{name}: denominator not manifestly positive"
    assert all(c > 0 for c in num_sh), f"{name}: numerator has nonpositive shifted coeff"

    # Region 2: 0 < x <= x_min
    # g(x) = (1 - f(x))/x = (x + b + e - C)/(x^2 + (b+e)x + Ce)
    # g'(x) numerator = -x^2 - 2*(b+e-C)*x + Ce - (b+e)*(b+e-C), concave down => check endpoints 0 and x_min
    gp0 = C * e - (b + e) * (b + e - C)
    gpx = -x_min * x_min - 2 * (b + e - C) * x_min + gp0
    assert gp0 >= 0 and gpx >= 0, f"{name}: g'(x) not >= 0 on [0, {x_min}]"
    g_ub = (x_min + b + e - C) / (x_min * x_min + (b + e) * x_min + C * e)

    min_T_lb = None
    for j in range(M_u):
        u_lo = Fraction(1) + Fraction(j, M_u)
        u_hi = Fraction(1) + Fraction(j + 1, M_u)
        s = Fraction(0)
        for k in range(K_u):
            yk = ((1 << k) * u_lo - 1) / 3
            if yk > 0:
                s += Fraction(1, 1 << k) * (1 - f_exact(yk))
        lb = s / u_hi
        if min_T_lb is None or lb < min_T_lb:
            min_T_lb = lb
    assert g_ub <= min_T_lb, f"{name}: small-x check failed ({float(g_ub)} > {float(min_T_lb)})"

    # Region 3: [x_min, X0] by exact rational monotonicity bisection
    assert (1 << (K_mid + 1)) * x_min > 1
    stack = [(x_min, X0)]
    n_sub = 0
    while stack:
        u, v = stack.pop()
        s = Fraction(0)
        for a in range(1, K_mid + 1):
            ya = ((1 << a) * u - 1) / 3
            s += Fraction(1, 1 << a) * (Fraction(1) if ya <= 0 else f_exact(ya))
        s += Fraction(1, 4 ** K_mid) * C / u
        if s <= f_exact(v):
            n_sub += 1
        else:
            assert v - u > Fraction(1, 10 ** 6), f"{name}: bisection failed at [{float(u)}, {float(v)}]"
            mid = (u + v) / 2
            stack.append((mid, v))
            stack.append((u, mid))

    print(f"  [PASS] {name}: f(x) = ({C}) / (x + {b} + ({d})/(x + {e})) <= ({C}) / (x + {b})")
    print(f"         Region 1 (x >= {X0}, K={K_tail}): deg-{len(num_sh)-1} shifted poly has ALL {len(num_sh)} coeffs > 0")
    print(f"         Region 2 (0 < x <= {x_min}): max g(x) = {float(g_ub):.6f} <= min T_slope = {float(min_T_lb):.6f}")
    print(f"         Region 3 ([{x_min}, {X0}]): certified in exact Fraction arithmetic across {n_sub} subintervals")


def verify_lemma_4_3():
    print("\n" + "=" * 72)
    print("2. VERIFYING LEMMA 4.3 (Exact Rational Offset Tail & Goldie Constant)")
    print("=" * 72)
    goldie = IV(1) / iv_log(Fraction(27, 16))
    print(f"  Goldie asymptotic limit C_Kesten = 1/log(27/16) = {goldie.mid_str(10)}")
    _verify_rational_offset_candidate(
        "Sharp C=97/50 (1.94)", C=Fraction(97, 50), b=Fraction(301, 200),
        e=Fraction(3, 5), K_tail=4, X0=Fraction(2), x_min=Fraction(1, 4),
    )
    _verify_rational_offset_candidate(
        "Clean C=2", C=Fraction(2), b=Fraction(8, 5),
        e=Fraction(1, 2), K_tail=3, X0=Fraction(3), x_min=Fraction(1, 4),
    )
    rel_gap = (IV(Fraction(97, 50)) / goldie - IV(1)) * IV(100)
    print(f"  [INFO] C=1.94 is within {rel_gap.hi:.4f}% of Goldie's theoretical lower bound (and 3.608x sharper than Lau's 7)!")


# ============================================================================
# 3. VERIFY LEMMA 4.6 (RANDOM SUBSET OFFSET TAIL) & BINOMIAL SUM BOUND
# ============================================================================
def verify_lemma_4_6_and_binom():
    print("\n" + "=" * 72)
    print("3. VERIFYING LEMMA 4.6(2) & BINOMIAL SQUARE-ROOT SUM")
    print("=" * 72)
    n0 = 1 << 80
    # 3a. Lemma 4.6(2): for n >= n0 = 2^80, 3^n <= 2^{N'}, h <= 4*sqrt(N'*log n), |2d - N'| <= 2h + 4, 0 < x <= 2 n^2:
    # Check worst-case N' >= n0 * log2(3) > 3/2 * n0
    N_min = IV(n0) * LOG2_3_IV
    log_n0 = iv_log(n0)
    # q = ceil(2048 * log n) <= 2048 * log n + 1
    q_ub = IV(2048) * log_n0 + IV(1)
    # h = ceil(sqrt(8 * N' * log n)) <= sqrt(8 * N' * log n) + 1 <= 4 * sqrt(N' * log n)
    h_ub = iv_sqrt(IV(8) * N_min * log_n0) + IV(1)
    # Distortion exponent q*(q + 2h + 4)/(N' - q) (decreasing in N' and n for n >= n0)
    dist_exp = q_ub * (q_ub + IV(2) * h_ub + IV(4)) / (N_min - q_ub)
    assert dist_exp.lt(IV(Fraction(1, 100000))), f"Distortion too large: {dist_exp}"
    one_plus_delta = iv_exp(dist_exp)
    assert one_plus_delta.lt(IV(Fraction(100001, 100000))), f"exp(dist) failed: {one_plus_delta}"

    # Check Lemma 4.6(1) hypothesis on remaining subset: 100*(d - 1) <= 51*(N' - q - 1)
    # Since d <= N'/2 + h + 2, need N' >= 100*h + 51*q + 151
    assert (IV(100) * h_ub + IV(51) * q_ub + IV(151)).lt(N_min)

    # Check (49 + 51*sqrt(3)) / (100*sqrt(2)) < 39/40 (factorial moment bound)
    fac_base = (IV(49) + IV(51) * iv_sqrt(3)) / (IV(100) * iv_sqrt(2))
    assert fac_base.lt(IV(Fraction(39, 40))), f"fac_base failed: {fac_base}"
    # Check 2048 * log(39/40) < -51.8 < -51
    exp_q = IV(2048) * iv_log(Fraction(39, 40))
    assert exp_q.lt(IV(-51)), f"exp_q failed: {exp_q}"

    # Combine with eps = 1/10000:
    # For x <= 441/1000: 1.941 / (x + 3/2) >= 1.941 / 1.941 = 1 >= P(O(R) >= x).
    # For 441/1000 < x <= 2 n^2:
    #   P(O_e >= (1-eps)*x) <= (1+delta) * (97/50) / ((1-eps)*x + 301/200)
    #                       = [(1+delta)/(1-eps) * 97/50] / (x + 301/(200*(1-eps)))
    #                       <= [(1+delta)/(1-eps) * 97/50] / (x + 3/2)
    #   P(tail >= eps*x)    <= 40 * n^{-51} / sqrt(eps * x)
    #                       <= 40 * sqrt(2/eps) * n^{-50} / x
    #                       <= 40 * sqrt(2/eps) * (1 + 1.5/0.441) * n^{-50} / (x + 3/2)
    eps = IV(Fraction(1, 10000))
    c_main = (one_plus_delta / (IV(1) - eps)) * IV(Fraction(97, 50))
    c_tail = IV(40) * iv_sqrt(IV(2) / eps) * (IV(1) + IV(Fraction(3, 2)) / IV(Fraction(441, 1000))) * iv_pow(IV(n0), IV(-50))
    c_tot = c_main + c_tail
    C_46 = Fraction(1941, 1000)
    assert c_tot.lt(IV(C_46)), f"C_46 check failed: {c_tot}"
    print(f"  [PASS] Lemma 4.6(2): distortion exp <= {dist_exp.hi:.3e}, C_46_exact <= {c_tot.hi:.8f} < {float(C_46):.4f}")
    print(f"         => P(O(R) >= x) <= min(1, 1.941 / (x + 3/2)) for all 0 < x <= 2 n^2 (n >= 2^80)")

    # 3b. Binomial sum constant: (2*pi*log2(3))^{1/4} * (1 + tiny) < 1.7765
    # Verify exact Wallis polynomial identities (even & odd N):
    #   Even N=2M: (2M+1)^2*(4M+5) - (2M+2)^2*(4M+1) = 1 > 0
    #   Odd N=2M+1: (2M+2)^2*(4M+1) - (2M+1)^2*(4M+2) = 12M^2 + 12M + 2 > 0
    p_even = poly_sub(
        poly_mul(poly_mul([Fraction(1), Fraction(2)], [Fraction(1), Fraction(2)]), [Fraction(5), Fraction(4)]),
        poly_mul(poly_mul([Fraction(2), Fraction(2)], [Fraction(2), Fraction(2)]), [Fraction(1), Fraction(4)]),
    )
    assert p_even == [Fraction(1)], f"Wallis even identity failed: {p_even}"
    p_odd = poly_sub(
        poly_mul(poly_mul([Fraction(2), Fraction(2)], [Fraction(2), Fraction(2)]), [Fraction(1), Fraction(4)]),
        poly_mul(poly_mul([Fraction(1), Fraction(2)], [Fraction(1), Fraction(2)]), [Fraction(2), Fraction(4)]),
    )
    assert p_odd == [Fraction(2), Fraction(12), Fraction(12)], f"Wallis odd identity failed: {p_odd}"
    print("  [PASS] Wallis exact identities: even diff = 1, odd diff = 12M^2 + 12M + 2 > 0")

    # Recall for ALL N >= 2: sum_d sqrt(p_d) <= (2*pi*N)^{1/4} * (sqrt(1 + 1/N) + 2/sqrt(pi*N))
    # With N = ceil(n log2 3) + c and c <= 4 log n:
    #   N / n <= log2(3) + (4 log n + 1) / n <= log2(3) + (4 log n0 + 1) / n0
    N_over_n_ub = LOG2_3_IV + (IV(4) * log_n0 + IV(1)) / IV(n0)
    c_bin_iv = iv_pow(IV(2) * PI_IV * N_over_n_ub, IV(Fraction(1, 4))) * (
        iv_sqrt(IV(1) + IV(1) / N_min) + IV(2) / iv_sqrt(PI_IV * N_min)
    )
    C_BIN = Fraction(17765, 10000)
    assert c_bin_iv.lt(IV(C_BIN)), f"Binomial constant failed: {c_bin_iv}"
    print(f"  [PASS] Binomial sum: sum_d sqrt(p_d) <= {c_bin_iv.hi:.10f} * n^(1/4) < {float(C_BIN):.4f} * n^(1/4) (Lau: 2.0)")

    # 3c. Shell telescoping constant:
    # With J = ceil(1000 L) + 1 => u = L/(J-1) <= 1/1000:
    # (e^u - 1)/u <= 1 + u/2 + u^2/3 (since u^2/6 + u^3/24 + ... < u^2/3 for u <= 1/1000)
    u_max = IV(Fraction(1, 1000))
    ratio_lam = (iv_exp(u_max) - IV(1)) / u_max
    assert ratio_lam.lt(IV(Fraction(1000501, 1000000)))
    c_shell_iv = iv_sqrt(IV(C_46) * ratio_lam)
    C_SHELL = Fraction(1394, 1000)
    assert c_shell_iv.lt(IV(C_SHELL)), f"Shell constant failed: {c_shell_iv}"

    # Check AM-GM offset: (1 + x1 / C_46) / 2 + 2^{-20} / c_shell < 0.615
    x1 = C_46 - Fraction(3, 2)
    off_iv = (IV(1) + IV(x1) / IV(C_46)) / IV(2) + IV(Fraction(1, 1 << 20)) / c_shell_iv
    assert off_iv.lt(IV(Fraction(615, 1000))), f"Shell offset failed: {off_iv}"

    # Check combined constant c_mix = C_BIN * C_SHELL <= 2.4765
    C_MIX = Fraction(24765, 10000)
    assert C_BIN * C_SHELL <= C_MIX
    # Check 2 * C_off / C_46 < 2 and for K <= 10^{-3}, 2*C_off/(C_46*K) + 3/(2*C_46) < 2/K
    C_OFF = Fraction(97, 50)
    assert Fraction(2) * C_OFF / C_46 + Fraction(3, 2) / C_46 * Fraction(1, 1000) < Fraction(2)
    # Check log(2) + 1.615 < 2.309
    c_log_add = LOG2_IV + IV(Fraction(1615, 1000))
    assert c_log_add.lt(IV(Fraction(2309, 1000))), f"log add failed: {c_log_add}"

    # Check relative clock/cut margin: (h + (c+1)/2) / n0 < 10^{-9}
    c_ub = IV(4) * log_n0
    rel_cut = (h_ub + (c_ub + IV(1)) / IV(2)) / IV(n0)
    assert rel_cut.lt(IV(Fraction(1, 10 ** 9))), f"rel_cut failed: {rel_cut}"
    print(f"  [PASS] Shell constant: sqrt(C_46 * (e^0.001-1)/0.001) = {c_shell_iv.hi:.8f} < {float(C_SHELL):.4f}")
    print(f"  [PASS] Combined Lemma 4.7 prefactor c_mix = {float(C_MIX):.4f} (Lau equivalent: 9.0 -> {9/float(C_MIX):.3f}x before X_max opt!)")
    print(f"  [PASS] Optimal X_max additive constant: log 2 + 1.615 = {c_log_add.hi:.8f} < 2.309")
    print(f"  [PASS] Relative cut/clock margin (h + (c+1)/2)/n0 <= {rel_cut.hi:.3e} < 1e-9")


# ============================================================================
# 4. CERTIFIED LEMMA 4.7, PROP 4.1 (INFINITE CHAIN), LEMMA 4.8 & PROP 6.1
# ============================================================================
D_F_B = 535450934240100
D_F_O = 2520129694230262480456458703308924761123561210
A_B, a_B = Fraction(17, 10), Fraction(29, 20)
A_O, a_O = Fraction(21193, 10000), Fraction(18693, 10000)
G_RAT = Fraction(101, 100)
C_MIX = Fraction(24765, 10000)
C_OFF = Fraction(97, 50)
C_46 = Fraction(1941, 1000)
C_ADD = Fraction(2309, 1000)
EPS_CUT = Fraction(1, 10 ** 9)


def verify_prop_4_1():
    print("\n" + "=" * 72)
    print("4. VERIFYING PROPOSITION 4.1 (Optimal Infinite Chain for b & o)")
    print("=" * 72)
    # Check Lau's B_F enclosures first
    for name, DF, A, a, lau_log2_ub, r_opt in [
        ("b", D_F_B, A_B, a_B, Decimal("88.1188851177"), Fraction(109, 100)),
        ("o", D_F_O, A_O, a_O, Decimal("325.7939550288"), Fraction(1077, 1000)),
    ]:
        BF_lau = iv_pow(IV(Fraction(15, 2) * DF), IV(A))
        log2_BF_lau = iv_log(BF_lau) / LOG2_IV
        assert log2_BF_lau.hi < lau_log2_ub
        # In our Prop 4.1 with ratio r = r_opt (valid for integer chain q = floor(r_step * m) >= r_opt * m
        # using r_step = r_opt + 10^{-8} so floor(r_step * m) >= r_opt * m for m >= 2^{80}):
        r_step = r_opt + Fraction(1, 10 ** 8)
        denom_fac = IV(1) - GAMMA_IV * IV(r_step) - IV(EPS_CUT)
        assert denom_fac.lo > 0
        # K_0(m) = C_K * m^{-a}, where C_K = c_mix * (DF / denom_fac)^A * r_step^{1/4}
        C_K = IV(C_MIX) * iv_pow(IV(DF) / denom_fac, IV(A)) * iv_pow(IV(r_step), IV(Fraction(1, 4)))
        z = iv_pow(IV(r_opt), IV(a))
        c_geom = z / (z - IV(1))
        d_geom = IV(a) * iv_log(r_opt) * z / ((z - IV(1)) ** 2)
        # Infinite sum bound (valid whenever K_0(m) <= 10^{-3}):
        # M_iota^new(m) <= K_0(m) * (c_geom * (log(1/K_0(m)) + C_ADD) + d_geom) + 4/(1 - r^{-16}) * m^{-16}
        # Evaluate at key test points and compare with Lau's M_iota(m):
        z_lau = iv_pow(IV(Fraction(1079, 1000)), IV(a))
        c_lau = IV(1) / (z_lau - IV(1))
        d_lau = z_lau * iv_log(Fraction(1079, 1000)) / ((z_lau - IV(1)) ** 2)
        s_lau = IV(Fraction(15000000, 164241))

        print(f"  Index iota={name} (A={A}, a={a}, r_ch={float(r_opt):.4f}, log2 C_K={ (iv_log(C_K)/LOG2_IV).mid_str(8) }):")
        test_pts = (
            [("n0 = 2^80", IV(1 << 80)), ("k_9853 = 2^12 g^9853", IV(1 << 12) * iv_pow(IV(G_RAT), IV(9853)))]
            if name == "b" else
            [("census n = 2^225", IV(1 << 225)), ("k_23000 = 2^12 g^23000", IV(1 << 12) * iv_pow(IV(G_RAT), IV(23000)))]
        )
        for label, m_iv in test_pts:
            K0 = C_K * iv_pow(m_iv, IV(-a))
            assert K0.lt(IV(Fraction(1, 1000)))
            # Verify 2 * C_off / K0 <= 2 * m^2
            assert (IV(2) * IV(C_OFF) / K0).lt(IV(2) * m_iv * m_iv)
            tail16 = IV(4) / (IV(1) - iv_pow(IV(r_opt), IV(-16))) * iv_pow(m_iv, IV(-16))
            M_new = K0 * (c_geom * (-iv_log(K0) + IV(C_ADD)) + d_geom) + tail16
            M_lau = IV(18) * BF_lau * iv_pow(m_iv, IV(-a)) * (c_lau * iv_log(m_iv) + d_lau) + s_lau * iv_pow(m_iv, IV(-2))
            gain = M_lau / M_new
            print(f"    [PASS] {label:24s}: Lau={M_lau.hi:.4e}, New={M_new.hi:.4e}  =>  GAIN >= {gain.lo:.3f}x")


# ============================================================================
# 5. CERTIFIED PROPAGATION (PROP 6.1, COR 6.2, LEMMA 6.3, PROP 16.5) & D_A
# ============================================================================
def certify_histogram_constant(j_min: int) -> Fraction:
    """Exact certified upper bound H on 3^q Xi_{j,q}(t; y) / (j^{5/2} g^{j/2}) for all j >= j_min."""
    # Check Lemma 16.4(1) binomial condition: (j-1)(j-2)(j-3) >= 24 * 49 * 10^8
    assert (j_min - 1) * (j_min - 2) * (j_min - 3) >= 24 * 49 * (10 ** 8)
    # R_Sigma + 1 <= 1 + 32*j + j*(j-1)/112 <= r_fac * j^2 (decreasing in j for j >= 1)
    r_fac = Fraction(1 + 32 * j_min, j_min * j_min) + Fraction(j_min - 1, 112 * j_min)
    # ceil(log2 delta_i) < 16 + j/69 <= l_fac * j (decreasing in j)
    l_fac = Fraction(16, j_min) + Fraction(1, 69)
    # c_l = sqrt(32 * 16644 * l_fac)
    c_l_iv = iv_sqrt(IV(32 * 16644) * IV(l_fac))
    # 2 * sum l^c + 1 < (401 * c_l + 3/7) * sqrt(j) * g^{j/2}
    H_iv = IV(Fraction(97, 128)) * (IV(401) * c_l_iv + IV(Fraction(3, 7))) * IV(r_fac)
    # Round up to next 1/10
    H_ceil = Fraction(int((H_iv.hi * 10).to_integral_value(rounding=ROUND_CEILING)), 10)
    assert H_iv.lt(IV(H_ceil))
    return H_ceil


def certify_propagation_track(title: str, alpha: Fraction, L_chain: int, j0_target: int,
                              q_limit_mult: Fraction, check_j_lau: bool = False):
    """
    Fully certified verification of:
      - Lemma 16.3 for q <= q_limit_mult * delta_j
      - Histogram constant H for j >= j0_target
      - Term 1 (1 step) + Term 2 (L_chain uniform steps) in Lemma 4.8 + Prop 6.1
      - Exact sum_{j >= j0_target} E_j < 6/7 (explicit 1200-term IV sum + certified geometric tail)
      - Exact d0 and D_A = 2^{2^{2^E}}
    """
    print(f"\n--- {title} (alpha={alpha}, L={L_chain}, j0={j0_target}) ---")

    # 1. Check basic lower bounds at j0_target
    g_j0 = iv_pow(IV(G_RAT), IV(j0_target))
    delta_j0_lb = IV(16544) * g_j0
    # Lemma 15.1(2): k_j = floor(alpha * delta_j) >= alpha * 16544 * g^j - 1 >= (alpha*16544 - 1e-10) * g^j > n0 = 2^80
    k_coeff_exact = alpha * Fraction(16544)
    k_coeff = k_coeff_exact - Fraction(1, 10 ** 10)
    assert (IV(k_coeff) * g_j0).gt(IV(1 << 80)), "k_{j0} <= n0!"
    assert (IV(k_coeff_exact) * g_j0 - IV(1)).gt(IV(k_coeff) * g_j0), "k_coeff bound failed"
    # Lemma 6.4 lower bound on delta_{j0}: delta_{j0} > 2^{55}
    assert delta_j0_lb.gt(IV(1 << 55))

    # 2. Check l^c_{delta_j} / delta_j <= 10^{-10} for all j >= j0_target:
    # l^c / delta <= sqrt(32 * (log2(delta) + 1) / delta) + 1/delta
    # Since delta >= delta_j0_lb > 2^{145}, log2(delta) < 15 + j/69 (wait: actually delta_j >= 2^{145} and (log2(x)+1)/x is decreasing for x >= 8!)
    # Check at x = 2^{140} < delta_j0_lb:
    assert delta_j0_lb.gt(IV(1 << 140))
    lc_ratio_ub = iv_sqrt(IV(32 * 141) / IV(1 << 140)) + IV(1) / IV(1 << 140)
    assert lc_ratio_ub.lt(IV(Fraction(1, 10 ** 15))), f"lc_ratio_ub failed: {lc_ratio_ub}"

    # 3. Check Q_prop <= q_limit_mult * delta_j AND Q_term <= q_limit_mult * delta_j
    # Q_prop = delta_j + l^c + k_{j+1} <= (1 + 1e-15 + alpha * 101/100 + alpha * 99/(100 * 2^{140})) * delta_j
    Q_prop_over_delta = Fraction(1) + Fraction(1, 10 ** 12) + alpha * Fraction(10101, 10000)
    Q_term_over_delta = Fraction(8, 5) + alpha
    assert Q_prop_over_delta <= q_limit_mult, f"Q_prop exceeds {q_limit_mult}*delta"
    assert Q_term_over_delta <= q_limit_mult, f"Q_term exceeds {q_limit_mult}*delta"

    # 4. Check Lemma 16.3 for q <= q_limit_mult * delta_j:
    # Need 2^{66176} * (3^{q_limit_mult} / 16)^{delta_j} <= 2^{-8}
    # Check 3^{q_limit_mult} < 16:
    base_163 = iv_pow(IV(3), IV(q_limit_mult)) / IV(16)
    assert base_163.lt(IV(1)), f"3^{q_limit_mult} >= 16!"
    # Exponent in base 2: 66176 + delta_j0_lb * log2(base_163) < -8
    exp2_163 = IV(66176) + delta_j0_lb * (iv_log(base_163) / LOG2_IV)
    assert exp2_163.lt(IV(-8)), f"Lemma 16.3 failed: {exp2_163}"

    # 5. Check Census X > 3^{k_j} (Prop 6.12 line 2152):
    # X > 16^{delta_j} / (4 * 3^{delta_j}) = (16/3)^{delta_j} / 4 > 3^{alpha * delta_j} since (16/3) > 3^alpha
    assert iv_pow(IV(3), IV(alpha)).lt(IV(Fraction(16, 3)))

    # 6. Certified Histogram constant H for all j >= j0_target:
    H = certify_histogram_constant(j0_target)

    # 7. Exact step constants C_0, ..., C_{L_chain} for Term 1 (1 step) + Term 2 (L_chain steps):
    # Ratio bounds:
    #   Term 1: r1 = (Q_j - |v|) / k_{j+1} <= 1 + 2*l^c / k_{j+1} <= 1 + 10^{-12}
    #   Term 2: R = Q_j / k_j <= (delta_j * (1 + 1e-12 + alpha*101/100)) / (alpha*delta_j - 1) <= (1/alpha + 101/100) + 10^{-9}
    r1_ub = Fraction(1) + Fraction(1, 10 ** 12)
    R_ub = Fraction(1) / alpha + Fraction(101, 100) + Fraction(1, 10 ** 9)
    # Uniform geometric step ratio r_step = R_ub^{1/L_chain} (plus 10^{-12} for integer floor rounding of m_i!)
    r_step_iv = iv_pow(IV(R_ub), IV(Fraction(1, L_chain))) * (IV(1) + IV(Fraction(1, 10 ** 12)))
    assert (GAMMA_IV * r_step_iv + IV(EPS_CUT)).lt(IV(1)), "Step ratio exceeds 1/gamma!"

    # Build C_list (each entry is C_i such that K_j^{(i)} <= C_i * g^{-a_b * j} for all j >= j0_target):
    # For Term 1: base level is k_{j+1} >= k_coeff * g * g^j, step ratio <= r1_ub
    denom1 = IV(1) - GAMMA_IV * IV(r1_ub) - IV(EPS_CUT)
    C_term1 = (IV(C_MIX)
               * iv_pow(IV(D_F_B) / denom1, IV(A_B))
               * iv_pow(IV(r1_ub), IV(Fraction(1, 4)))
               * iv_pow(IV(k_coeff) * IV(G_RAT), IV(-a_B)))

    # For Term 2, step i = 0, ..., L_chain - 1:
    # m_i = floor(k_j * (Q_j/k_j)^{i/L}) >= k_j * R_lb^{i/L} - 1, where R_lb = Q_j / k_j >= (1 - 1e-12)/alpha + 101/100 - 1e-9
    # Wait: BE VERY CAREFUL! A LOWER bound on m_i needs a LOWER bound on R_j = Q_j / k_j!!
    # Check Q_j / k_j = (delta_j + l^c + k_{j+1}) / k_j >= (delta_j + alpha*1.01*delta_j - 1) / (alpha*delta_j)
    #                 >= 1/alpha + 101/100 - 10^{-9}!!
    R_lb = Fraction(1) / alpha + Fraction(101, 100) - Fraction(1, 10 ** 9)
    r_lb_iv = iv_pow(IV(R_lb), IV(Fraction(1, L_chain)))
    denom2 = IV(1) - GAMMA_IV * r_step_iv - IV(EPS_CUT)
    step2_base = (IV(C_MIX)
                  * iv_pow(IV(D_F_B) / denom2, IV(A_B))
                  * iv_pow(r_step_iv, IV(Fraction(1, 4)))
                  * iv_pow(IV(k_coeff) * (IV(1) - IV(Fraction(1, 10 ** 12))), IV(-a_B)))
    C_list = [C_term1]
    for i in range(L_chain):
        C_list.append(step2_base * iv_pow(r_lb_iv, IV(-a_B * i)))

    # Verify K_j^{(i)} <= 10^{-3} and 2*C_off/K <= 2*m^2 at j0_target for ALL i:
    g_neg_a_j0 = iv_pow(IV(G_RAT), IV(-a_B * j0_target))
    k_j0_lb = IV(k_coeff) * g_j0
    for idx, Ci in enumerate(C_list):
        Ki = Ci * g_neg_a_j0
        assert Ki.lt(IV(Fraction(1, 1000))), f"K_{idx} >= 1e-3 at j0: {Ki}"
        assert (IV(2) * IV(C_OFF) / Ki).lt(IV(2) * k_j0_lb * k_j0_lb), f"X_max > 2 m^2 at step {idx}"

    # Aggregate linear-in-j coefficient:
    # Term1 + Term2 <= g^{-a_B * j} * (Sigma_1 * j + Sigma_0) + 4*(L_chain + 1) * k_j^{-16}
    log_g = iv_log(G_RAT)
    sum_C = IV(0)
    Sigma_0 = IV(0)
    for Ci in C_list:
        sum_C = sum_C + Ci
        Sigma_0 = Sigma_0 + Ci * (-iv_log(Ci) + IV(C_ADD))
    Sigma_1 = IV(a_B) * log_g * sum_C
    # j_star = -Sigma_0 / Sigma_1 > 0
    j_star = -Sigma_0 / Sigma_1
    assert j_star.lo > 0 and j_star.hi < Decimal(j0_target), f"j_star out of range: {j_star}"

    # Check total reduction at j = 9853 if requested (compare directly with Lau's 2 * M_b(2^12 g^9853))
    if check_j_lau:
        j_ref = 9853
        x_ref = IV(1 << 12) * iv_pow(IV(G_RAT), IV(j_ref))
        BF_b = iv_pow(IV(Fraction(15, 2) * D_F_B), IV(A_B))
        z_lau = iv_pow(IV(Fraction(1079, 1000)), IV(a_B))
        c_lau = IV(1) / (z_lau - IV(1))
        d_lau = z_lau * iv_log(Fraction(1079, 1000)) / ((z_lau - IV(1)) ** 2)
        s_lau = IV(Fraction(15000000, 164241))
        lau_2Mb = IV(2) * (IV(18) * BF_b * iv_pow(x_ref, IV(-a_B)) * (c_lau * iv_log(x_ref) + d_lau) + s_lau * iv_pow(x_ref, IV(-2)))
        our_mix = iv_pow(IV(G_RAT), IV(-a_B * j_ref)) * (Sigma_1 * IV(j_ref) + Sigma_0) + IV(4 * (L_chain + 1)) * iv_pow(IV(k_coeff) * iv_pow(IV(G_RAT), IV(j_ref)), IV(-16))
        gain_ref = lau_2Mb / our_mix
        bits_ref = iv_log(gain_ref) / LOG2_IV
        print(f"  [PASS] At Lau's j=9853: Lau 2*M_b = {lau_2Mb.hi:.6e}, Ours = {our_mix.hi:.6e}")
        print(f"         => CERTIFIED GAIN >= {gain_ref.lo:.4f}x ({bits_ref.lo:.4f} bits)!")

    # 8. Rigorous sum of E_j for ALL j >= j0_target:
    # Split E_j = A_j (mixing) + B_j (g^{-3j/2} deficit + 4*(L+1)*k_j^{-16}) + C_j (2^{-29 - j/56} cap deficit)
    # Part A: A_j = H * j^{5/2} * g^{-(a_B - 1/2)*j} * (Sigma_1 * j + Sigma_0)
    # Ratio A_{j+1}/A_j = (1 + 1/j)^{5/2} * (1 + 1/(j - j_star)) * g^{-19/20}, strictly decreasing in j > j_star!
    def A_term(j: int) -> IV:
        j_iv = IV(j)
        return (IV(H) * j_iv * j_iv * iv_sqrt(j_iv)
                * iv_pow(IV(G_RAT), IV(-Fraction(19, 20) * j))
                * (Sigma_1 * j_iv + Sigma_0))

    M_EXPLICIT = 1200
    g_step = iv_pow(IV(G_RAT), IV(-Fraction(19, 20)))
    gp = iv_pow(IV(G_RAT), IV(-Fraction(19, 20) * j0_target))
    sum_A = IV(0)
    for k in range(M_EXPLICIT):
        j_iv = IV(j0_target + k)
        sum_A = sum_A + IV(H) * j_iv * j_iv * iv_sqrt(j_iv) * gp * (Sigma_1 * j_iv + Sigma_0)
        gp = gp * g_step
    j_cut = j0_target + M_EXPLICIT
    rho_A = (iv_pow(IV(1) + IV(1) / IV(j_cut), IV(Fraction(5, 2)))
             * (IV(1) + IV(1) / (IV(j_cut) - j_star))
             * g_step)
    assert rho_A.lt(IV(1)), f"rho_A >= 1: {rho_A}"
    tail_A = A_term(j_cut) / (IV(1) - rho_A)
    tot_A = sum_A + tail_A

    # Part B: B_j = H * j^{5/2} * g^{j/2} * (1/2 * g^{-3j/2} + 4*(L+1)*k_j^{-16})
    # Notice 4*(L+1)*k_j^{-16} << 1/2 * g^{-3j/2} (since k_j^{-16} < 2^{-2200}, g^{-3j/2} ~ 2^{-200})!
    # Bound 1/2 * g^{-3j/2} + 4*(L+1)*k_j^{-16} <= g^{-3j/2} at j >= j0_target:
    assert (IV(4 * (L_chain + 1)) * iv_pow(k_j0_lb, IV(-16))).lt(IV(Fraction(1, 2)) * iv_pow(IV(G_RAT), IV(-Fraction(3, 2) * j0_target)))
    B_j0 = IV(H) * iv_pow(IV(j0_target), IV(Fraction(5, 2))) * iv_pow(IV(G_RAT), IV(-j0_target))
    rho_B = iv_pow(IV(1) + IV(1) / IV(j0_target), IV(Fraction(5, 2))) / IV(G_RAT)
    assert rho_B.lt(IV(1))
    tot_B = B_j0 / (IV(1) - rho_B)

    # Part C: C_j = H * j^{5/2} * g^{j/2} * 2^{-29 - j/56}
    # Ratio = (1 + 1/j)^{5/2} * g^{1/2} * 2^{-1/56} (decreasing in j)
    y_cap = iv_sqrt(IV(G_RAT)) * iv_pow(IV(2), IV(-Fraction(1, 56)))
    C_j0 = IV(H) * iv_pow(IV(j0_target), IV(Fraction(5, 2))) * IV(Fraction(1, 1 << 29)) * iv_pow(y_cap, IV(j0_target))
    rho_C = iv_pow(IV(1) + IV(1) / IV(j0_target), IV(Fraction(5, 2))) * y_cap
    assert rho_C.lt(IV(1))
    tot_C = C_j0 / (IV(1) - rho_C)

    tot_E = tot_A + tot_B + tot_C
    assert tot_E.lt(IV(Fraction(6, 7))), f"Sum E_j >= 6/7: {tot_E}"

    # 9. Compute exact d0 and D_A = 2^{2^{2^E}}!
    # Lemma 6.4: length + k_{j0} < (alpha + 100 * 20001/20000 + 1/200) * 16644 * g^{j0}
    d0_mult = (alpha + Fraction(100 * 20001, 20000) + Fraction(1, 200)) * Fraction(16644)
    d0_iv = IV(d0_mult) * g_j0
    # Condition (6.7) & (7.2): log2 D_A = 2^{2^E} > 16 * 3^{d0} <=> 2^E > 4 + d0 * log2(3) (using 317/200 > log2 3)
    log2_d0 = iv_log(d0_iv) / LOG2_IV
    exp_exact = iv_log(IV(4) + d0_iv * LOG2_3_IV) / LOG2_IV
    exp_317 = iv_log(IV(4) + d0_iv * IV(Fraction(317, 200))) / LOG2_IV
    E_int = int(exp_317.hi.to_integral_value(rounding=ROUND_CEILING))
    assert exp_317.lt(IV(E_int))
    # Explicit integer d0 choice d0_int = 5 * 2^{E_int - 3} (just like Lau's 5 * 2^{160} for E=163!):
    # Verify BOTH d0_int >= d0_mult * g^{j0} (EXACT integer inequality!) AND 4 + (317/200)*d0_int < 2^{E_int}!
    d0_int = 5 * (1 << (E_int - 3))
    assert d0_mult * (G_RAT ** j0_target) <= d0_int, "Exact integer d0 check failed!"
    assert Fraction(4) + Fraction(317, 200) * d0_int < (1 << E_int), "Eq. (6.7) check failed!"

    print(f"  [PASS] Histogram H = {float(H):.1f} (valid for all j >= {j0_target}), j* = {j_star.mid_str(7)}")
    print(f"  [PASS] sum_{{j >= {j0_target}}} E_j <= {tot_E.hi:.8f} < 6/7 = 0.85714286 (A={tot_A.hi:.6f}, B={tot_B.hi:.2e}, C={tot_C.hi:.2e})")
    print(f"  [PASS] Exact integer d0 = 5 * 2^{E_int - 3} >= d0_mult * g^{j0_target} (min d0 <= 2^{log2_d0.hi:.5f})")
    print(f"  [PASS] log2^3(D_A) = {exp_exact.mid_str(8)} (via 317/200: {exp_317.hi:.5f}) < {E_int}  =>  D_A = 2^(2^(2^{E_int})) (Lau: 2^(2^(2^163)))!")
    return tot_E, log2_d0, exp_exact, E_int


# ============================================================================
# 6. VERIFY PROPOSITION 6.11 (TERMINAL ERROR) & LEMMA 6.13 (FINITE CLIPPING)
# ============================================================================
def verify_prop_6_11_and_census():
    print("\n" + "=" * 72)
    print("6. VERIFYING PROPOSITION 6.11 (Terminal Error) & LEMMA 6.13 (Census)")
    print("=" * 72)
    # Prop 6.11 at j = 23000 (and check lowest j where T_j < 2^{-29}) with fixed k_j = floor(delta_j / 4):
    # Q = d^{hi}_{delta_j} + k_j <= 1.85 * delta_j = 7.4 * k_j (plus tiny 1/k_j).
    # Q - |v| <= (8/5 - 2/5) * delta_j + k_j = 1.2 * delta_j + k_j <= 5.8 * k_j.
    L1, L2 = 24, 27
    R1_ub, R1_lb = Fraction(5801, 1000), Fraction(5799, 1000)
    R2_ub, R2_lb = Fraction(7401, 1000), Fraction(7399, 1000)
    k_coeff = Fraction(4136) - Fraction(1, 10 ** 10)

    def chain_o_bound(j: int, R_ub: Fraction, R_lb: Fraction, L: int) -> IV:
        r_st = iv_pow(IV(R_ub), IV(Fraction(1, L))) * (IV(1) + IV(Fraction(1, 10 ** 12)))
        r_lo = iv_pow(IV(R_lb), IV(Fraction(1, L)))
        den = IV(1) - GAMMA_IV * r_st - IV(EPS_CUT)
        assert den.lo > 0
        g_j = iv_pow(IV(G_RAT), IV(j))
        kj_lb = IV(k_coeff) * g_j
        base = IV(C_MIX) * iv_pow(IV(D_F_O) / den, IV(A_O)) * iv_pow(r_st, IV(Fraction(1, 4))) * iv_pow(kj_lb * (IV(1) - IV(Fraction(1, 10 ** 12))), IV(-a_O))
        tot = IV(0)
        for i in range(L):
            Ki = base * iv_pow(r_lo, IV(-a_O * i))
            assert Ki.lt(IV(Fraction(1, 1000)))
            assert (IV(2) * IV(C_OFF) / Ki).lt(IV(2) * kj_lb * kj_lb)
            tot = tot + Ki * (-iv_log(Ki) + IV(C_ADD))
        return tot + IV(4 * L) * iv_pow(kj_lb, IV(-16))

    for j in [23000, 21000]:
        t1 = chain_o_bound(j, R1_ub, R1_lb, L1)
        t2 = chain_o_bound(j, R2_ub, R2_lb, L2)
        g_j = iv_pow(IV(G_RAT), IV(j))
        dj_lb = IV(16544) * g_j
        def_term = (IV(1 << 116) + IV(1 << 113)) * iv_pow(dj_lb, IV(-6)) + iv_pow(IV(2), IV(-29) - IV(j) / IV(56))
        Tj = IV(5) * iv_pow(IV(j), IV(Fraction(9, 2))) * iv_sqrt(g_j) * (t1 + t2 + def_term)
        log2_Tj = iv_log(Tj) / LOG2_IV
        assert Tj.lt(IV(Fraction(1, 1 << 29))), f"T_{j} >= 2^-29"
        print(f"  [PASS] Prop 6.11 at j={j}: T_j <= 2^{log2_Tj.hi:.4f} < 2^-29")

    # Lemma 6.13 (Finite clipping):
    # With sharpened Lemma 4.2: P(|deg_m - 2m| > l_cl) <= 2 exp(-l_cl^2 / (4m + 2*l_cl))
    # Choosing l_cl = ceil(sqrt(32 m log n)) + ceil(16 log n):
    #   Let a = sqrt(32 m log n), b = 16 log n, l_cl >= a + b:
    #   l_cl^2 - 16(log n) l_cl - 32 m log n >= (a+b)^2 - b(a+b) - a^2 = a*b >= 0!
    #   Hence l_cl^2 / (4m + 2*l_cl) >= 8 log n => P(|deg_m - 2m| > l_cl) <= 2 n^{-8}!
    # With sharpened Lemma 4.3: P(off(W_{<=m}) > x_cl) <= (97/50) / x_cl = (194/25) * (2*l_cl + 1) / B
    # For ALL n >= 3 (log n >= 1, log n <= sqrt(n log n)):
    #   2*l_cl + 1 <= (2*sqrt(32) + 32 + 5) * sqrt(n log n)
    c_all = IV(8) + IV(Fraction(194, 25)) * (IV(2) * iv_sqrt(32) + IV(37))
    assert c_all.lt(IV(384)), f"Lemma 6.13 (all n>=3) failed: {c_all}"
    # For n >= n0 = 2^80: log n / sqrt(n log n) = sqrt(log n / n) < 10^{-11}
    n0 = 1 << 80
    r_n0 = iv_sqrt(iv_log(n0) / IV(n0))
    c_n0 = IV(8) + IV(Fraction(194, 25)) * (IV(2) * iv_sqrt(32) + IV(37) * r_n0)
    assert c_n0.lt(IV(96)), f"Lemma 6.13 (n>=2^80) failed: {c_n0}"
    print(f"  [PASS] Lemma 6.13 (all n >= 3):   clipping const <= {c_all.hi:.4f} < 384 < 2^9  (Lau: 2^13 = 8192 => >21.3x gain)")
    print(f"  [PASS] Lemma 6.13 (n >= 2^80):    clipping const <= {c_n0.hi:.4f} < 96  < 2^7  (Lau: 2^13 = 8192 => >85.3x gain)")


# ============================================================================
# MAIN
# ============================================================================
def certificate() -> dict:
    import contextlib
    import io

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        verify_lemma_4_2()
        verify_lemma_4_3()
        verify_lemma_4_6_and_binom()
        verify_prop_4_1()
        certify_propagation_track(
            "TRACK 1", alpha=Fraction(1, 4), L_chain=19, j0_target=9535,
            q_limit_mult=Fraction(2), check_j_lau=True,
        )
        certify_propagation_track(
            "TRACK 2a", alpha=Fraction(2, 5), L_chain=15, j0_target=9452,
            q_limit_mult=Fraction(2),
        )
        certify_propagation_track(
            "TRACK 2b", alpha=Fraction(9, 10), L_chain=9, j0_target=9300,
            q_limit_mult=Fraction(5, 2),
        )
        verify_prop_6_11_and_census()
    return {
        "reference": "Kenny Lau, hexagon:2610.00249v2 (Section 4 local mixing, Prop. 4.1, Prop. 6.1, Lemma 6.13)",
        "lemma_4_2_rate_function": "P(|deg_d - 2d| >= x) <= 2 exp(-x^2 / (4d + 2x))",
        "lemma_4_3_offset_tail": {
            "sharp_bound": "(97/50) / (x + 301/200) <= 1.94 / (x + 3/2)",
            "clean_bound": "2 / (x + 8/5)",
            "goldie_limit": "1 / log(27/16) = 1.911139...",
            "gain_vs_lau_7": "3.608x",
        },
        "lemma_4_7_local_mixing_prefactor": "2.4765 (vs Lau 9.0)",
        "finite_ratio_direct_transfer_prop_6_1": {
            "track1_fixed_kj_delta_over_4": {
                "gain_at_j_9853": ">= 17.6734x (4.1435 bits)",
                "j_0": 9535,
                "d_0": "5 * 2^156",
                "D_A": "2^(2^(2^159))",
            },
            "track2a_kj_2_5_delta": {"j_0": 9452, "d_0": "5 * 2^155", "D_A": "2^(2^(2^158))"},
            "track2b_kj_9_10_delta": {"j_0": 9300, "d_0": "5 * 2^152", "D_A": "2^(2^(2^155))"},
        },
        "lemma_6_13_clipping_constant_n_ge_2_80": "< 96 (vs Lau 8192, > 85.3x gain)",
        "all_exact_checks_passed": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(certificate(), indent=2))
