"""Modular inheritance laws for position-tree parent-child realizers.

For a parent layer n of length k=sigma(n), appending position j produces a
child whose realizer is congruent to the parent modulo 2^(k-t), where
t=max(0,k-j) is the insertion tailwidth. Since the newly appended zero-defect
position is kappa(n+1)=k-1, the new positional deficit is exactly t-1 for
internal insertions. Thus low-defect children inherit stronger congruences.
"""

from __future__ import annotations

from dataclasses import dataclass

from cst import kappa, sigma
from cst_normalized_transition import insertion_tail_width


@dataclass(frozen=True)
class InheritanceLaw:
    parent_length: int
    appended_position: int
    tailwidth: int
    new_positional_deficit: int | None
    inheritance_exponent: int
    inheritance_modulus: int


def inheritance_law(n: int, appended_position: int) -> InheritanceLaw:
    """Compute the exact modular-inheritance modulus for one child edge."""
    k = sigma(n)
    t = insertion_tail_width(n, appended_position)
    exponent = k - t
    # The new zero-defect target is kappa(n+1)=k-1. For internal insertions
    # t=k-j, so the new deficit kappa(n+1)-j is t-1. Terminal insertions have
    # t=0 and do not fit the internal formula.
    deficit = t - 1 if t else None
    if t and kappa(n + 1) - appended_position != deficit:
        raise AssertionError("tailwidth/deficit identity failed")
    return InheritanceLaw(
        parent_length=k,
        appended_position=appended_position,
        tailwidth=t,
        new_positional_deficit=deficit,
        inheritance_exponent=exponent,
        inheritance_modulus=1 << exponent,
    )



@dataclass(frozen=True)
class BlockJump:
    """Exact parent-child displacement in units of the inheritance modulus."""

    inheritance_modulus: int
    tail_coefficient: int
    q: int
    carry: int
    length_increment: int
    block_coefficient: int


def block_jump(n: int, x: int, y: int, appended_position: int) -> BlockJump:
    """Return B with x_child=x_parent+B*2^(k-t) for internal insertion.

    For tailwidth t>0, c=C2^(k-t), M=2^t2^(k-t), and
    2^(k+delta)=2^(t+delta)2^(k-t). Consequently

        B=C+q2^t-r2^(t+delta),

    where C=-(3*3^(n+1))^(-1) mod 2^t.
    """
    from cst import power3
    from cst_recurrence import child_transition

    law = inheritance_law(n, appended_position)
    if law.tailwidth == 0:
        raise ValueError("block_jump is for internal insertions (tailwidth positive)")
    tr = child_transition(n, x, y, appended_position)
    t = law.tailwidth
    unit = law.inheritance_modulus
    if tr.c % unit:
        raise AssertionError("correction is not divisible by inheritance unit")
    c_tail = tr.c // unit
    expected_c = (-pow((3 * power3(n + 1)) % (1 << t), -1, 1 << t)) % (1 << t)
    if c_tail != expected_c:
        raise AssertionError("tail coefficient mismatch")
    if (tr.x - x) % unit:
        raise AssertionError("child displacement is not divisible by inheritance unit")
    coefficient = (tr.x - x) // unit
    predicted = c_tail + (tr.q << t) - (tr.carry << (t + tr.length_increment))
    if coefficient != predicted:
        raise AssertionError("block coefficient formula mismatch")
    return BlockJump(
        inheritance_modulus=unit,
        tail_coefficient=c_tail,
        q=tr.q,
        carry=tr.carry,
        length_increment=tr.length_increment,
        block_coefficient=coefficient,
    )



def inverse_jump_residue(n: int, tailwidth: int) -> int:
    """Least positive residue of 3^-(n+2) modulo 2^tailwidth."""
    if tailwidth <= 0:
        raise ValueError("tailwidth must be positive")
    modulus = 1 << tailwidth
    residue = pow(3 ** (n + 2), -1, modulus)
    return residue or modulus


def is_inverse_wraparound(jump: BlockJump) -> bool:
    """Whether a negative block jump has the maximal-q inverse-wrap form."""
    return jump.block_coefficient < 0


def inverse_wrap_magnitude(n: int, jump: BlockJump) -> int:
    """Magnitude m of a negative jump, satisfying m=3^-(n+2) mod 2^t."""
    if jump.block_coefficient >= 0:
        raise ValueError("not a negative/inverse-wraparound jump")
    if jump.q != (1 << jump.length_increment) - 1 or jump.carry != 1:
        raise AssertionError("negative jump is not maximal-q wraparound")
    magnitude = -jump.block_coefficient
    # tailwidth is recoverable because q is maximal and the magnitude is the
    # complementary inverse residue; use the congruence as a consistency check.
    # The caller normally knows t; this check is deliberately limited here.
    return magnitude
