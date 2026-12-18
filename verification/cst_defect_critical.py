"""Defect-expanded critical-gap equations.

For actual admissible positions, the defect-expanded margin congruence turns a
critical top gap G into

    F(3^(J+1)G+B) = 3^(J-j*)2^(k-1)  (mod D),

where J clears the Christoffel carry and all defect indices, and B is the
positive defect-monomial sum. In the negative-cofactor case F=-E this unfolds
to the exact positive linear equation

    LD = E(3^(J+1)G+B)+3^(J-j*)2^(k-1).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from cst import power3
from cst_defect_margin import positional_defect_terms


@dataclass(frozen=True)
class DefectCriticalData:
    positions: tuple[int, ...]
    clearing_index: int
    clearing_power: int
    carry_power: int
    defect_sum: int
    cofactor: int
    denominator: int
    length: int
    weight: int

    def congruence_matches(self, gap: int) -> bool:
        lhs = self.cofactor * (self.clearing_power * gap + self.defect_sum)
        rhs = self.carry_power * (1 << (self.length - 1))
        return (lhs - rhs) % self.denominator == 0


def defect_critical_data(positions: Sequence[int], christoffel_data) -> DefectCriticalData:
    positions = tuple(positions)
    terms = positional_defect_terms(positions, christoffel_data.weight, christoffel_data.length)
    clearing = max([christoffel_data.carry_index, *[j for j, _, _ in terms]])
    defect_sum = sum(
        power3(clearing - j) * (1 << shifted)
        for j, _, shifted in terms
    )
    return DefectCriticalData(
        positions=positions,
        clearing_index=clearing,
        clearing_power=power3(clearing + 1),
        carry_power=power3(clearing - christoffel_data.carry_index),
        defect_sum=defect_sum,
        cofactor=christoffel_data.cofactor,
        denominator=christoffel_data.denominator,
        length=christoffel_data.length,
        weight=christoffel_data.weight,
    )


def least_defect_critical_gap(data: DefectCriticalData) -> int:
    modulus = data.denominator
    cofactor_inverse = pow(data.cofactor % modulus, -1, modulus)
    power_inverse = pow(data.clearing_power % modulus, -1, modulus)
    target = (
        data.carry_power * (1 << (data.length - 1))
    ) % modulus * cofactor_inverse % modulus
    gap = (target - data.defect_sum) % modulus * power_inverse % modulus
    return gap or modulus


def negative_exact_quotient(data: DefectCriticalData, gap: int) -> int:
    if data.cofactor >= 0:
        raise ValueError("requires negative cofactor")
    if not data.congruence_matches(gap):
        raise ValueError("not a critical-gap congruence solution")
    numerator = (-data.cofactor) * (data.clearing_power * gap + data.defect_sum) + data.carry_power * (1 << (data.length - 1))
    if numerator % data.denominator:
        raise AssertionError("positive numerator is not divisible by D")
    return numerator // data.denominator


def negative_valuation_identity(data: DefectCriticalData, gap: int, quotient: int) -> bool:
    """Check 2^(k-1)(2L-C)=3^dL+E(3^(J+1)G+B)."""
    if data.cofactor >= 0:
        raise ValueError("requires negative cofactor")
    E = -data.cofactor
    left = (1 << (data.length - 1)) * (2 * quotient - data.carry_power)
    right = (
        power3(data.weight) * quotient
        + E * (data.clearing_power * gap + data.defect_sum)
    )
    return left == right
