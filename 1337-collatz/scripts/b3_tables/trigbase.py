#!/usr/bin/env python3
"""
audit-b3h25: rigorous base tables for e(x) = cos(2 pi x) + i sin(2 pi x), written for orbaud.c.

Two tables, each 2^14 rows:
  TA[a] = e(a / 2^14),  0 <= a < 2^14
  TB[b] = e(b / 2^28),  0 <= b < 2^14
so e(i / 2^28) = TA[i >> 14] * TB[i & (2^14-1)] for every 0 <= i < 2^28.

Method (independent of MPFR):
  * pi is enclosed with Machin's formula pi = 16 atan(1/5) - 4 atan(1/239), exact Fractions,
    alternating-series remainder bounds;
  * theta = 2 pi x is enclosed in fixed point 2^-F (F = 160) as [thl, thh];
  * cos, sin at the exact point thl/2^F by Taylor series in fixed point with separate
    lower/upper chains (every product/division floored for the lower chain, ceiled for the
    upper chain) and the first omitted term as the Lagrange remainder bound;
  * widened by (thh - thl)/2^F (cos, sin are 1-Lipschitz);
  * written as integers lo <= 2^62 v <= hi.
Output: trigbase.txt, one line per row: "cl ch sl sh" (TA rows first, then TB rows).
Sanity: compares with math.cos/sin (float only as a sanity check, never as a bound), exact
values at quarter turns, and lo <= hi with width <= 2.
"""
import math
from fractions import Fraction as Fr
from pathlib import Path

F = 160
ONE = 1 << F
OUTB = 62


def atan_inv_bounds(n, K=80):
    s = Fr(0)
    for k in range(K):
        s += Fr((-1) ** k, (2 * k + 1) * n ** (2 * k + 1))
    err = Fr(1, (2 * K + 1) * n ** (2 * K + 1))
    return s - err, s + err


a5l, a5h = atan_inv_bounds(5)
a239l, a239h = atan_inv_bounds(239)
PI_LO = 16 * a5l - 4 * a239h
PI_HI = 16 * a5h - 4 * a239l
assert Fr(314159265358979323846264338327950288, 10**35) < PI_LO < PI_HI < Fr(314159265358979323846264338327950289, 10**35)
assert PI_HI - PI_LO < Fr(1, 2**300)
PIL = (PI_LO.numerator << F) // PI_LO.denominator          # floor
PIH = -((-(PI_HI.numerator << F)) // PI_HI.denominator)    # ceil


def fdiv(x, d):   # floor
    return x // d


def cdiv(x, d):   # ceil
    return -((-x) // d)


def cos_sin_point(t):
    """t >= 0 integer, x = t/2^F <= 7.  Returns (cl, ch, sl, sh) at scale 2^F with
    cl <= 2^F cos x <= ch, sl <= 2^F sin x <= sh."""
    assert 0 <= t <= 7 * ONE
    x2l = fdiv(t * t, ONE)
    x2h = cdiv(t * t, ONE)
    # cos: terms c_n = x^{2n}/(2n)!, alternating signs
    tl = th = ONE
    cl = ch = 0
    n = 0
    while True:
        if n % 2 == 0:
            cl += tl
            ch += th
        else:
            cl -= th
            ch -= tl
        d = (2 * n + 1) * (2 * n + 2)
        tl = fdiv(tl * x2l, ONE * d)
        th = cdiv(th * x2h, ONE * d)
        n += 1
        if th <= 1 and n > 4:
            break
    # remainder: |R| <= first omitted term <= th; also absorb nothing else (th >= true term)
    cl -= th
    ch += th
    # sin: s_n = x^{2n+1}/(2n+1)!
    tl = th = t
    sl = sh = 0
    n = 0
    while True:
        if n % 2 == 0:
            sl += tl
            sh += th
        else:
            sl -= th
            sh -= tl
        d = (2 * n + 2) * (2 * n + 3)
        tl = fdiv(tl * x2l, ONE * d)
        th = cdiv(th * x2h, ONE * d)
        n += 1
        if th <= 1 and n > 4:
            break
    sl -= th
    sh += th
    return cl, ch, sl, sh


def row(num, den_log2):
    """enclosure of e(num / 2^den_log2) at scale 2^62."""
    # theta = 2 pi num / 2^den_log2 in [thl, thh] (fixed point 2^-F); num >= 0
    thl = (2 * PIL * num) >> den_log2
    thh = -((-(2 * PIH * num)) >> den_log2)
    w = thh - thl
    assert 0 <= w < (1 << 8)
    cl, ch, sl, sh = cos_sin_point(thl)
    # sanity on the point evaluation (exact at t = 0)
    assert cl <= ch and sl <= sh and ch - cl < (1 << 8) and sh - sl < (1 << 8)
    cl -= w + 1
    ch += w + 1
    sl -= w + 1
    sh += w + 1
    sft = F - OUTB
    out = (cl >> sft, -((-ch) >> sft), sl >> sft, -((-sh) >> sft))
    if num == 0:
        out = (1 << OUTB, 1 << OUTB, 0, 0)   # e(0) = 1 exactly
    return out


def main():
    rows = []
    for a in range(1 << 14):
        rows.append(row(a, 14))
    for b in range(1 << 14):
        rows.append(row(b, 28))
    S = float(1 << OUTB)
    for idx, (cl, ch, sl, sh) in enumerate(rows):
        x = (idx / (1 << 14)) if idx < (1 << 14) else ((idx - (1 << 14)) / (1 << 28))
        assert cl <= ch and sl <= sh and ch - cl <= 2 and sh - sl <= 2, idx
        c, s = math.cos(2 * math.pi * x), math.sin(2 * math.pi * x)
        assert abs(cl / S - c) < 1e-14 and abs(sl / S - s) < 1e-14, (idx, cl / S, c)
        assert -(1 << OUTB) - 2 <= cl and ch <= (1 << OUTB) + 2
    # exact quarter turns lie inside the enclosures
    q = 1 << 12
    P62 = 1 << OUTB
    for a, (c, s) in ((q, (0, P62)), (2 * q, (-P62, 0)), (3 * q, (0, -P62))):
        cl, ch, sl, sh = rows[a]
        assert cl <= c <= ch and sl <= s <= sh, (a, rows[a])
    # 1/8 turn: cos = sin = 2^-1/2; check (2^62 cos)^2 enclosure brackets 2^123
    cl, ch, sl, sh = rows[1 << 11]
    assert cl * cl <= (1 << 123) <= ch * ch and sl * sl <= (1 << 123) <= sh * sh
    with open(Path(__file__).resolve().parent / "trigbase.txt", "w") as f:
        for r in rows:
            f.write("%d %d %d %d\n" % r)
    print("trigbase: rows", len(rows), "max width", max(max(r[1] - r[0], r[3] - r[2]) for r in rows))


if __name__ == "__main__":
    main()
