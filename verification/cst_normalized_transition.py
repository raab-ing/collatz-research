"""Normalized parent-child transition coordinates.

The position-tree recurrence becomes especially transparent after dividing by
the parent modulus M=2^sigma(n). Internal insertions near the end of a word
produce low-denominator rational thresholds; small child realizers are exactly
small positive approaches to those thresholds.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from cst import sigma
from cst_recurrence import child_transition, ChildTransition


@dataclass(frozen=True)
class NormalizedTransition:
    transition: ChildTransition
    parent_u: Fraction
    correction_u: Fraction
    q: int
    length_increment: int
    carry: int
    threshold: Fraction
    threshold_gap: Fraction
    child_u: Fraction


def normalized_transition(n: int, x: int, y: int, appended_position: int) -> NormalizedTransition:
    tr = child_transition(n, x, y, appended_position)
    modulus = 1 << sigma(n)
    parent_u = Fraction(x, modulus)
    correction_u = Fraction(tr.c, modulus)
    base = 1 << tr.length_increment
    # child_x/M = parent_u+correction_u+q-carry*base.
    # When carry=1, write this as parent_u-threshold.
    threshold = Fraction(tr.carry * base - tr.q) - correction_u
    threshold_gap = parent_u - threshold
    child_u = Fraction(tr.x, modulus * base)
    if tr.carry:
        if parent_u + correction_u + tr.q - tr.carry * base != threshold_gap:
            raise AssertionError("normalized threshold decomposition failed")
    if Fraction(tr.x, modulus) != parent_u + correction_u + tr.q - tr.carry * base:
        raise AssertionError("unnormalized child decomposition failed")
    return NormalizedTransition(
        transition=tr,
        parent_u=parent_u,
        correction_u=correction_u,
        q=tr.q,
        length_increment=tr.length_increment,
        carry=tr.carry,
        threshold=threshold,
        threshold_gap=threshold_gap,
        child_u=child_u,
    )


def insertion_tail_width(n: int, appended_position: int) -> int:
    """Return sigma(n)-j for an internal insertion, or 0 for a terminal one."""
    return max(0, sigma(n) - appended_position)
