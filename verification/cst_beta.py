"""Beta-transformation sign geometry of normalized cyclic margins."""

from __future__ import annotations


def beta_step(c: float, bit: int, digit: int) -> float:
    """Approximate floating-point fractional beta step."""
    return ((3 if bit else 1) * c - digit) / 2


def positive_to_negative_digit(c: float, bit: int, digit: int) -> bool:
    """Whether this positive-state transition enters the negative region."""
    return c >= 0 and beta_step(c, bit, digit) < 0


def negative_to_positive_digit(c: float, bit: int, digit: int) -> bool:
    """Whether this negative-state transition exits into the positive region."""
    return c < 0 and beta_step(c, bit, digit) > 0


def separation_certified(bits: tuple[int, ...] | list[int]) -> bool:
    """Whether D exceeds the universal affine-correction scale (3/2)^k.

    The exact integer form avoids floating point:
        D 2^k > 3^k.
    In this regime every negative margin has magnitude below D, so all
    fractional cyclic carriers are confined to the open unit interval.
    """
    k = len(bits)
    d = sum(bits)
    gap = (1 << k) - 3**d
    return gap > 0 and gap * (1 << k) > 3**k


def negative_double_wrap_exits_unit_interval(z: int, gap: int) -> bool:
    """Algebraic check: z<0 and digit 2 on an odd bit force z'<-D."""
    if z >= 0:
        return False
    return 3 * z - 2 * gap < -2 * gap
