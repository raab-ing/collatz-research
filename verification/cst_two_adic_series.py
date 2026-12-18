"""Two-adic series form of coefficient-stopping realizers.

If positions alpha_1<...<alpha_d determine a coefficient-stopping class and
k=sigma(d-1), its least realizer x satisfies the congruence

    x = -sum_{i=1}^d 2^alpha_i / 3^i   (mod 2^k),

where division by 3^i is interpreted in the 2-adic units (equivalently as a
modular inverse modulo 2^k). Thus the realizer is the low-bit reduction of a
shifted sum of 2-adic units. Appending a new position j changes the previous
realizer by an odd multiple of 2^j, producing a signed positional expansion

    x = 3 + sum_{i=3}^d b_i 2^alpha_i,   b_i odd.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from cst import kappa, power3, sigma, solution_for_positions
from cst_inheritance import block_jump


def correction_sum(positions: Sequence[int]) -> int:
    weight = len(positions)
    return sum(
        power3(weight - i) * (1 << alpha)
        for i, alpha in enumerate(positions, start=1)
    )


def canonical_solution(positions: Sequence[int]):
    n = len(positions) - 1
    modulus = 1 << sigma(n)
    inverse = pow(power3(n + 1) % modulus, -1, modulus)
    correction = correction_sum(positions)
    return solution_for_positions(n, tuple(positions), correction, inverse)


def two_adic_series_residue(positions: Sequence[int]) -> int:
    """Least positive residue of -sum 2^alpha_i/3^i modulo the class modulus."""
    n = len(positions) - 1
    modulus = 1 << sigma(n)
    total = 0
    for i, alpha in enumerate(positions, start=1):
        total = (total + ((1 << alpha) % modulus) * pow(3, -i, modulus)) % modulus
    return (-total) % modulus


@dataclass(frozen=True)
class PositionalExpansion:
    positions: tuple[int, ...]
    coefficients: tuple[int, ...]
    realizer: int

    def reconstructed_realizer(self) -> int:
        return 3 + sum(
            coefficient * (1 << alpha)
            for coefficient, alpha in zip(self.coefficients, self.positions[2:])
        )


def positional_expansion(positions: Sequence[int]) -> PositionalExpansion:
    """Compute coefficients b_i in x=3+sum b_i2^alpha_i along one lineage."""
    positions = tuple(positions)
    coefficients: list[int] = []
    for edge in range(1, len(positions) - 1):
        parent_positions = positions[: edge + 1]
        parent = canonical_solution(parent_positions)
        appended = positions[edge + 1]
        jump = block_jump(edge, parent.x, parent.y, appended)
        coefficients.append(jump.block_coefficient)
    realizer = canonical_solution(positions).x
    expansion = PositionalExpansion(positions, tuple(coefficients), realizer)
    if expansion.reconstructed_realizer() != realizer:
        raise AssertionError("positional expansion does not reconstruct realizer")
    return expansion


def appended_defect(positions: Sequence[int], index: int) -> int:
    """Zero-defect deficit kappa(index-1)-alpha_index using 1-based index."""
    return kappa(index - 1) - positions[index - 1]


def coefficient_defect_bound(positions: Sequence[int]) -> int:
    """Maximum observed |b_i|/2^(s_i+3) numerator denominator as a rational check.

    The rigorous bound is |b_i|<2^(s_i+3). This helper returns the largest
    integer ceiling ratio scaled by 1024, useful for regression tests and for
    seeing how sharp the inequality is empirically.
    """
    expansion = positional_expansion(positions)
    worst_num = 0
    worst_den = 1
    for offset, coefficient in enumerate(expansion.coefficients, start=3):
        deficit = appended_defect(positions, offset)
        bound = 1 << (deficit + 3)
        if worst_num * bound < abs(coefficient) * worst_den:
            worst_num, worst_den = abs(coefficient), bound
    return (worst_num * 1024 + worst_den - 1) // worst_den
