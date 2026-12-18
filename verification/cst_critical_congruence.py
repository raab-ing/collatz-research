"""Exact critical-gap equations derived from Christoffel margin congruences."""

from __future__ import annotations

from dataclasses import dataclass

from cst import power3


@dataclass(frozen=True)
class CriticalEquation:
    sign: str
    cofactor_magnitude: int
    carry_index: int
    weight: int
    length: int
    denominator: int

    def dyadic_valuation_expression(self, L: int, G: int) -> int:
        base = L * power3(self.weight - self.carry_index - 1)
        defect = self.cofactor_magnitude * G
        return base + defect if self.sign == "negative" else base - defect


def critical_equation(christoffel_data) -> CriticalEquation:
    sign = "negative" if christoffel_data.cofactor < 0 else "positive"
    return CriticalEquation(
        sign=sign,
        cofactor_magnitude=abs(christoffel_data.cofactor),
        carry_index=christoffel_data.carry_index,
        weight=christoffel_data.weight,
        length=christoffel_data.length,
        denominator=christoffel_data.denominator,
    )


def least_critical_gap(christoffel_data) -> int:
    """Least positive solution G of A0 G = 2^(k-1) (mod D)."""
    coefficient = power3(christoffel_data.carry_index + 1) * christoffel_data.cofactor
    modulus = christoffel_data.denominator
    inverse = pow(coefficient % modulus, -1, modulus)
    return ((1 << (christoffel_data.length - 1)) * inverse) % modulus or modulus


def negative_recursive_pair(christoffel_data) -> tuple[int, int]:
    """Smaller-modulus Bezout reduction for a negative cofactor F=-E.

    With M=E3^(j+1), solve L0 D = 2^(k-1) (mod M) in the least positive
    residue L0. Then g0=(L0D-2^(k-1))/M and all negative-branch solutions
    are L=L0+tM, G=g0+tD. In particular the least positive critical gap is
    g0 modulo D.
    """
    if christoffel_data.cofactor >= 0:
        raise ValueError("requires negative cofactor")
    E = -christoffel_data.cofactor
    j = christoffel_data.carry_index
    small_modulus = E * power3(j + 1)
    target = (1 << (christoffel_data.length - 1)) % small_modulus
    inverse = pow(christoffel_data.denominator % small_modulus, -1, small_modulus)
    L0 = target * inverse % small_modulus or small_modulus
    g0 = (L0 * christoffel_data.denominator - (1 << (christoffel_data.length - 1))) // small_modulus
    return L0, g0


def validate_negative_critical_equation(eq: CriticalEquation, L: int, G: int) -> bool:
    """Validate LD=2^(k-1)+E3^(j+1)G and the derived valuation equation."""
    if eq.sign != "negative":
        raise ValueError("not a negative-cofactor equation")
    j = eq.carry_index
    k = eq.length
    E = eq.cofactor_magnitude
    exact = L * eq.denominator == (1 << (k - 1)) + E * power3(j + 1) * G
    valuation_expr = eq.dyadic_valuation_expression(L, G)
    scaled = (2 * L - 1) * (1 << (k - 1))
    expanded = power3(j + 1) * valuation_expr
    return exact and scaled == expanded


def validate_positive_critical_equation(eq: CriticalEquation, L: int, G: int) -> bool:
    """Validate the positive-quotient positive-cofactor branch.

    Here E3^(j+1)G-2^(k-1)=LD with L>0, equivalently

        3^(j+1)(EG+L3^(d-j-1))=2^(k-1)(2L+1).
    """
    if eq.sign != "positive":
        raise ValueError("not a positive-cofactor equation")
    j = eq.carry_index
    k = eq.length
    E = eq.cofactor_magnitude
    exact = E * power3(j + 1) * G - (1 << (k - 1)) == L * eq.denominator
    valuation_expr = E * G + L * power3(eq.weight - j - 1)
    scaled = (2 * L + 1) * (1 << (k - 1))
    expanded = power3(j + 1) * valuation_expr
    return exact and scaled == expanded
