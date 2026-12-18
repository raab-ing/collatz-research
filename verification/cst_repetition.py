"""Exact repetition factorization for non-coprime mechanical parameters."""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd

from cst import power3
from cst_christoffel_margin import correction, mechanical_positions


@dataclass(frozen=True)
class RepetitionData:
    weight: int
    length: int
    repetitions: int
    primitive_weight: int
    primitive_length: int
    transfer: int
    primitive_denominator: int
    denominator: int
    mechanical_correction: int
    primitive_correction: int

    @property
    def correction_factorizes(self) -> bool:
        return self.mechanical_correction == self.transfer * self.primitive_correction

    @property
    def denominator_factorizes(self) -> bool:
        return self.denominator == self.transfer * self.primitive_denominator


def repetition_data(weight: int, length: int) -> RepetitionData:
    g = gcd(weight, length)
    a = weight // g
    s = length // g
    transfer = sum(
        (1 << (r * s)) * power3((g - 1 - r) * a)
        for r in range(g)
    )
    return RepetitionData(
        weight=weight,
        length=length,
        repetitions=g,
        primitive_weight=a,
        primitive_length=s,
        transfer=transfer,
        primitive_denominator=(1 << s) - power3(a),
        denominator=(1 << length) - power3(weight),
        mechanical_correction=correction(mechanical_positions(weight, length)),
        primitive_correction=correction(mechanical_positions(a, s)),
    )
