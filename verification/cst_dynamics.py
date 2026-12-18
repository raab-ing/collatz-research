"""Exact affine dynamics in positional-memory coordinates."""

from __future__ import annotations

from fractions import Fraction

from cst import power3


def forward_memory_state(bits: tuple[int, ...] | list[int], x: int, steps: int) -> tuple[Fraction, Fraction, Fraction]:
    """Return (v,A,M) after accelerated steps through bits[:steps].

    The exact positional-memory affine form is

        v_t = A_t (x + M_t),
        A_t = 3^{w_t}/2^t,
        M_t = sum_{i<=w_t} 3^{-i}2^{alpha_i},

    where alpha_i are the odd positions within the prefix.  At the full length
    this becomes y=(3^d/2^k)(x+M), the normalized endpoint equation.
    """
    a = Fraction(1)
    memory = Fraction(0)
    weight = 0
    for t in range(steps):
        if bits[t]:
            weight += 1
            memory += Fraction(1 << t, power3(weight))
            a *= Fraction(3, 2)
        else:
            a *= Fraction(1, 2)
    return a * (x + memory), a, memory


def forward_iterates_memory(bits: tuple[int, ...] | list[int], x: int) -> list[tuple[int, Fraction, Fraction, Fraction]]:
    """Rows (t,v_t,A_t,M_t), including t=0."""
    rows = [(0, Fraction(x), Fraction(1), Fraction(0))]
    a = Fraction(1)
    memory = Fraction(0)
    weight = 0
    for t, bit in enumerate(bits, 1):
        if bit:
            weight += 1
            memory += Fraction(1 << (t - 1), power3(weight))
            a *= Fraction(3, 2)
        else:
            a *= Fraction(1, 2)
        rows.append((t, a * (x + memory), a, memory))
    return rows
