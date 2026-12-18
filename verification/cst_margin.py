"""Margin congruence modulo the descent denominator.

For a canonical class with correction q, weight d, length k, endpoints (x,y),
and D=2^k-3^d, the affine identity can be written

    q + 3^d (x-y) = D y.

Consequently the signed margin z=x-y satisfies

    z = -q 3^(-d) (mod D).

Moreover z lies in the short asymmetric window

    -M < z < D,

where M=q/3^d is normalized memory. Thus, when M<D, any negative margin is
represented modulo D within distance M below D. Repulsion of the margin residue
from the top edge of Z/DZ is therefore sufficient to exclude non-descent.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from cst import power3, sigma


@dataclass(frozen=True)
class MarginData:
    denominator: int
    residue: int
    normalized_memory: Fraction
    top_gap: int
    scaled_top_gap: Fraction
    signed_margin: int
    window_lower: Fraction
    window_upper: int


def margin_data(positions, correction: int, x: int, y: int) -> MarginData:
    n = len(positions) - 1
    d = n + 1
    k = sigma(n)
    denominator = (1 << k) - power3(d)
    inverse = pow(power3(d), -1, denominator)
    residue = (-correction * inverse) % denominator
    memory = Fraction(correction, power3(d))
    top_gap = denominator - residue if residue else denominator
    return MarginData(
        denominator=denominator,
        residue=residue,
        normalized_memory=memory,
        top_gap=top_gap,
        scaled_top_gap=Fraction(top_gap, 1) / memory,
        signed_margin=x - y,
        window_lower=-memory,
        window_upper=denominator,
    )


def validate_margin_window(data: MarginData) -> bool:
    """Check the exact window and residue representation for one class."""
    z = data.signed_margin
    if not (data.window_lower < z < data.window_upper):
        return False
    if z >= 0 and data.residue != z:
        return False
    if z < 0 and data.residue != data.denominator + z:
        return False
    return True
