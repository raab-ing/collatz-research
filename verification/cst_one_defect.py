"""Exact least realizers of one-defect accelerated-Syracuse valuation words.

A valuation word here has the form 1^U q 1^V with U,V>=1 and q>=2.
This is the simplest nontrivial testbed for the complementarity problem:
long valuation chains force congruences, and the size of the least realizer is
controlled by the 2-adic valuation of an explicit exponential sum.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import log2


def v2(x: int) -> int:
    if x == 0:
        raise ValueError("v2(0) is undefined")
    return (x & -x).bit_length() - 1


@dataclass(frozen=True)
class OneDefectRealizer:
    U: int
    q: int
    V: int
    modulus: int
    A: int
    m: int
    exponential_sum: int
    valuation: int
    total_valuation: int

    @property
    def exponent_ratio(self) -> float:
        return log2(self.m) / self.total_valuation


def one_defect_realizer(U: int, q: int, V: int) -> OneDefectRealizer:
    """Compute the exact least positive realizer of 1^U q 1^V.

    Write m+1=2^(U+1)A with A odd and N=q+V. The exact finite-word
    congruence is

        3^(U+1) A = 1-2^(q-1) (mod 2^N).

    The least realizer is obtained from the least positive residue A.
    Moreover L=3^(U+1)A+2^(q-1)-1 is positive and 2^N divides L, so
    N<=v2(L). This valuation inequality is the arithmetic heart of the
    uniform one-defect floor problem.
    """
    if U < 1 or V < 1 or q < 2:
        raise ValueError("require U,V>=1 and q>=2")
    N = q + V
    modulus = 1 << N
    rhs = (1 - (1 << (q - 1))) % modulus
    power = pow(3, U + 1, modulus)
    A = (rhs * pow(power, -1, modulus)) % modulus
    if A == 0 or A % 2 == 0:
        raise AssertionError("internal error: A must be positive and odd")
    m = (1 << (U + 1)) * A - 1
    L = pow(3, U + 1) * A + (1 << (q - 1)) - 1
    valuation = v2(L)
    if L % modulus:
        raise AssertionError("internal error: congruence failed")
    if valuation < N:
        raise AssertionError("internal error: valuation shorter than modulus")
    return OneDefectRealizer(
        U=U,
        q=q,
        V=V,
        modulus=modulus,
        A=A,
        m=m,
        exponential_sum=L,
        valuation=valuation,
        total_valuation=U + q + V,
    )


@dataclass(frozen=True)
class BezoutLift:
    """CRT/Bezout form of a one-defect realizer.

    The transition relation is

        3^(U+1) A - 2^(q-1) y = 1.

    A0,y0 is the minimal positive Bezout pair, with no trailing-run
    constraint. The trailing condition y=-1 (mod 2^(V+1)) is imposed by
    lifting y=y0+t3^(U+1), A=A0+t2^(q-1). Here r=v2(y0+1): if V+1<=r then
    t=0; otherwise t is nonzero and divisible by 2^r.
    """

    A0: int
    y0: int
    r: int
    t: int
    A: int
    y: int


def bezout_lift(U: int, q: int, V: int) -> BezoutLift:
    """Compute the exact Bezout/lift representation of a one-defect word."""
    if U < 1 or V < 1 or q < 2:
        raise ValueError("require U,V>=1 and q>=2")
    a = U + 1
    modulus = 1 << (q - 1)
    inverse = pow(pow(3, a, modulus), -1, modulus)
    A0 = inverse or modulus
    y0 = (pow(3, a) * A0 - 1) // (1 << (q - 1))
    r = v2(y0 + 1)

    lift_modulus = 1 << (V + 1)
    # Solve y0+1+t3^(U+1)=0 modulo 2^(V+1).
    t = (-(y0 + 1) * pow(pow(3, a, lift_modulus), -1, lift_modulus)) % lift_modulus
    A = A0 + t * (1 << (q - 1))
    y = y0 + t * pow(3, a)
    if pow(3, a) * A - (1 << (q - 1)) * y != 1:
        raise AssertionError("Bezout invariant failed")
    if (y + 1) % lift_modulus:
        raise AssertionError("trailing congruence failed")
    return BezoutLift(A0=A0, y0=y0, r=r, t=t, A=A, y=y)


def accelerated_syracuse(x: int) -> int:
    if x % 2 == 0:
        raise ValueError("accelerated Syracuse input must be odd")
    y = 3 * x + 1
    return y // (y & -y)


def valuation_word(x: int, length: int) -> tuple[int, ...]:
    value = x
    result = []
    for _ in range(length):
        result.append(v2(3 * value + 1))
        value = accelerated_syracuse(value)
    return tuple(result)


def brute_force_one_defect(U: int, q: int, V: int, search_limit: int) -> int:
    """Small-scale independent brute-force check of the least realizer."""
    wanted = (1,) * U + (q,) + (1,) * V
    length = len(wanted)
    for m in range(1, search_limit + 1, 2):
        if valuation_word(m, length) == wanted:
            return m
    raise ValueError("no realizer found below search_limit")
