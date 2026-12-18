"""Christoffel cofactor data for margin-residue congruences modulo D."""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd

from cst import power3


@dataclass(frozen=True)
class ChristoffelMarginData:
    weight: int
    length: int
    denominator: int
    inverse_shift: int
    parent_weight: int
    cofactor: int
    carry_index: int
    carry_position: int
    exponent_sum_identity: bool


def mechanical_positions(weight: int, length: int) -> tuple[int, ...]:
    return tuple((j * length) // weight for j in range(weight))


def correction(positions: tuple[int, ...]) -> int:
    weight = len(positions)
    return sum(power3(weight - 1 - j) * (1 << p) for j, p in enumerate(positions))


def christoffel_margin_data(weight: int, length: int) -> ChristoffelMarginData:
    if gcd(weight, length) != 1:
        raise ValueError("weight and length must be coprime")
    a, s = weight, length
    plus_inverse = pow(a, -1, s)
    r = (-plus_inverse) % s or s
    parent_weight = (r * a + 1) // s
    positions = mechanical_positions(a, s)
    carries = [j for j in range(a) if (j * s) % a == a - 1]
    if len(carries) != 1:
        raise AssertionError("carry index is not unique")
    jstar = carries[0]
    pstar = positions[jstar]
    return ChristoffelMarginData(
        weight=a,
        length=s,
        denominator=(1 << s) - power3(a),
        inverse_shift=r,
        parent_weight=parent_weight,
        cofactor=power3(parent_weight) - (1 << r),
        carry_index=jstar,
        carry_position=pstar,
        exponent_sum_identity=(r + pstar == s - 1),
    )


def validate_closed_form(data: ChristoffelMarginData) -> bool:
    positions = mechanical_positions(data.weight, data.length)
    q = correction(positions)
    monomial = power3(data.weight - 1 - data.carry_index) * (1 << (data.inverse_shift + data.carry_position))
    return (data.cofactor * q - monomial) % data.denominator == 0


def margin_closed_form_residue(data: ChristoffelMarginData, margin_residue: int) -> int:
    """Left side of 3^(j*+1) F R mod D in the margin closed form."""
    return (power3(data.carry_index + 1) * data.cofactor * margin_residue) % data.denominator


def expected_margin_monomial_residue(data: ChristoffelMarginData) -> int:
    return (-(1 << (data.length - 1))) % data.denominator
