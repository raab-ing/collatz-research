"""Exact rational-Dyck counts on semiconvergent first-crossing layers.

Write z=k-d.  The chord-positivity inequality for a binary word is

after splitting a prefix into z zeroes and w ones,

    w(k-d) > zd.

For coprime (k,d), the rational cycle lemma counts these words as
binomial(k,d)/k.  The coefficient-first-crossing inequality is stronger:
3^w > 2^t.  On upper semiconvergent layers there is no lattice point in the
narrow strip between the two boundaries, so the two counts coincide exactly.
"""

from __future__ import annotations

from math import comb, gcd

from cst import power3, sigma
from cst_word_count import count_first_crossing_words


def chord_cycle_count(length: int, weight: int) -> int:
    """Rational-Dyck count binom(k,d)/k for coprime parameters."""
    if gcd(length, weight) != 1:
        raise ValueError("the exact cycle count here requires gcd(k,d)=1")
    total = comb(length, weight)
    if total % length:
        raise AssertionError("coprime rational-Dyck count is not integral")
    return total // length


def chord_irrational_strip_witness(length: int, weight: int) -> tuple[int, int] | None:
    """Find a lattice point separating chord positivity from coefficient positivity.

    At prefix length t with w ones, chord positivity is wk>td.  The least
    possible such w is floor(td/k)+1.  If already 3^w<2^t, then that point is
    coefficient-crossed despite being chord-positive.  Since 3^w/2^t increases
    with w, no larger w needs to be checked at that t.
    """
    for t in range(1, length):
        w = (t * weight) // length + 1
        if power3(w) < (1 << t):
            return t, w
    return None


def exact_cycle_layer(n: int) -> bool:
    """Whether the layer has the exact binomial/k first-crossing count."""
    length = sigma(n)
    weight = n + 1
    return gcd(length, weight) == 1 and chord_irrational_strip_witness(length, weight) is None


def exact_cycle_count(n: int) -> int:
    length = sigma(n)
    weight = n + 1
    if not exact_cycle_layer(n):
        raise ValueError("layer does not satisfy the exact semiconvergent cycle criterion")
    return chord_cycle_count(length, weight)
