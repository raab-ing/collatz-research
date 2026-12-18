"""Defect-expanded Christoffel margin congruences.

The c=0 rational mechanical positions form a componentwise reference roof for
admissible positions in the layers tested. Each downward positional defect
contributes explicit monomials to the difference between mechanical and actual
corrections. Consequently high-memory (low-defect) classes have low-rank
margin-residue congruences modulo D.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from cst import power3
from cst_christoffel_margin import correction, mechanical_positions
from cst_margin import margin_data
from cst_two_adic_series import canonical_solution


@dataclass(frozen=True)
class DefectMarginCongruence:
    positions: tuple[int, ...]
    defect_terms: tuple[tuple[int, int, int], ...]
    clearing_index: int
    cofactor: int
    lhs_residue: int
    rhs_residue: int
    matches: bool


def positional_defect_terms(
    positions: Sequence[int], weight: int, length: int
) -> tuple[tuple[int, int, int], ...]:
    """Return unit-defect monomial coordinates (j, u, alpha_j+u).

    If mechanical position p exceeds actual position alpha by delta, then
    2^p-2^alpha=sum_{u=0}^{delta-1}2^(alpha+u). The returned tuple therefore
    has total positional defect many entries.
    """
    mechanical = mechanical_positions(weight, length)
    terms: list[tuple[int, int, int]] = []
    for j, (alpha, roof) in enumerate(zip(positions, mechanical)):
        if alpha > roof:
            raise ValueError("actual position exceeds mechanical roof")
        for u in range(roof - alpha):
            terms.append((j, u, alpha + u))
    return tuple(terms)


def defect_correction(positions: Sequence[int], weight: int, length: int) -> int:
    return sum(
        power3(weight - 1 - j) * (1 << shifted)
        for j, _, shifted in positional_defect_terms(positions, weight, length)
    )


def defect_margin_congruence(positions: Sequence[int], christoffel_data) -> DefectMarginCongruence:
    """Validate the defect-expanded margin identity for one actual class.

    With J=max(j*, defect indices), the exact congruence is

        3^(J+1) F R =
          -3^(J-j*) 2^(k-1)
          + F sum_{j,u} 3^(J-j) 2^(alpha_j+u)   (mod D).
    """
    positions = tuple(positions)
    weight = christoffel_data.weight
    length = christoffel_data.length
    terms = positional_defect_terms(positions, weight, length)
    defect_indices = [j for j, _, _ in terms]
    clearing = max([christoffel_data.carry_index, *defect_indices])
    q_actual = correction(positions)
    q_mechanical = correction(mechanical_positions(weight, length))
    q_defect = defect_correction(positions, weight, length)
    if q_mechanical - q_actual != q_defect:
        raise AssertionError("defect correction decomposition failed")
    solution = canonical_solution(positions)
    margin = margin_data(positions, q_actual, solution.x, solution.y)
    residue = margin.residue
    modulus = christoffel_data.denominator
    cofactor = christoffel_data.cofactor
    lhs = power3(clearing + 1) * cofactor * residue
    rhs = -power3(clearing - christoffel_data.carry_index) * (1 << (length - 1))
    rhs += cofactor * sum(
        power3(clearing - j) * (1 << shifted)
        for j, _, shifted in terms
    )
    return DefectMarginCongruence(
        positions=positions,
        defect_terms=terms,
        clearing_index=clearing,
        cofactor=cofactor,
        lhs_residue=lhs % modulus,
        rhs_residue=rhs % modulus,
        matches=(lhs - rhs) % modulus == 0,
    )
