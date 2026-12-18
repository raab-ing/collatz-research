"""Incoming-history/outgoing-run CRT placement tools.

At a maximal odd-run start x:
  * an outgoing run of length ell forces x = 2^ell-1 mod 2^(ell+1);
  * the previous t gaps between odd inputs determine x mod 3^t.

The two congruences are coprime and combine into one residue class of stride
3^t 2^(ell+1). This is the arithmetic coupling missing from pure forward
repetition arguments.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


def positions_of_ones(bits: Sequence[int]) -> tuple[int, ...]:
    return tuple(i for i, bit in enumerate(bits) if bit)


def odd_run_starts(bits: Sequence[int]) -> tuple[tuple[int, int], ...]:
    """Return (start_position, run_length) for every maximal run of ones."""
    result = []
    i = 0
    n = len(bits)
    while i < n:
        if not bits[i]:
            i += 1
            continue
        j = i
        while j < n and bits[j]:
            j += 1
        # A run reaching the end of the supplied finite word is not certified
        # maximal: its true length may continue beyond the truncation.
        if j < n:
            result.append((i, j - i))
        i = j
    return tuple(result)


def incoming_residue3(history: Sequence[int], modulus3: int | None = None) -> int:
    """Compute the incoming-history residue modulo 3^t.

    If gaps g_1,...,g_t separate consecutive odd inputs, then

        x_{j+1}=(3x_j+1)/2^(g_j).

    Iterating forward from zero modulo 3^t gives the forced residue of the
    current odd input; the unknown initial term is annihilated by 3^t.
    """
    t = len(history)
    mod = modulus3 or pow(3, t)
    residue = 0
    for gap in history:
        residue = (3 * residue + 1) * pow(2, -gap, mod) % mod
    return residue


def crt_coprime(residue_a: int, modulus_a: int, residue_b: int, modulus_b: int) -> tuple[int, int]:
    """Combine two congruences with coprime moduli.

    Returns (residue, product_modulus) with residue reduced modulo the product.
    """
    import math

    if math.gcd(modulus_a, modulus_b) != 1:
        raise ValueError("moduli must be coprime")
    residue = residue_a + modulus_a * (
        (residue_b - residue_a) * pow(modulus_a, -1, modulus_b) % modulus_b
    )
    return residue % (modulus_a * modulus_b), modulus_a * modulus_b


@dataclass(frozen=True)
class RunPlacement:
    start: int
    run_length: int
    depth: int
    history: tuple[int, ...]
    residue2: int
    modulus2: int
    residue3: int
    modulus3: int
    residue: int
    stride: int


def run_placements(bits: Sequence[int], depth: int) -> tuple[RunPlacement, ...]:
    """Compute joint incoming/outgoing CRT classes for all maximal odd runs."""
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    positions = positions_of_ones(bits)
    starts = dict(odd_run_starts(bits))
    result = []
    for index, position in enumerate(positions):
        if position not in starts:
            continue
        run_length = starts[position]
        used = min(index, depth)
        history = tuple(
            positions[z + 1] - positions[z]
            for z in range(index - used, index)
        )
        modulus3 = pow(3, used)
        residue3 = incoming_residue3(history, modulus3) if used else 0
        modulus2 = 1 << (run_length + 1)
        residue2 = (1 << run_length) - 1
        residue, stride = crt_coprime(residue2, modulus2, residue3, modulus3)
        result.append(
            RunPlacement(
                start=position,
                run_length=run_length,
                depth=used,
                history=history,
                residue2=residue2,
                modulus2=modulus2,
                residue3=residue3,
                modulus3=modulus3,
                residue=residue,
                stride=stride,
            )
        )
    return tuple(result)


def least_at_or_above(residue: int, stride: int, bound) -> int:
    """Least integer in a CRT class at or above an integer or rational bound."""
    from fractions import Fraction
    from math import floor

    x = Fraction(bound)
    # first >= x, matching the use of rational relaxed seeds in the literature
    n = floor((x - residue) / stride) + 1
    return residue + n * stride
