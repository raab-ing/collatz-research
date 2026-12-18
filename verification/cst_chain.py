"""Ladder-chain decomposition and exact concatenation memory for parity words."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from cst import power3


def correction_of_bits(bits: list[int] | tuple[int, ...]) -> int:
    positions = [i for i, bit in enumerate(bits) if bit]
    weight = len(positions)
    return sum(power3(weight - 1 - j) * (1 << alpha) for j, alpha in enumerate(positions))


def normalized_memory_of_bits(bits: list[int] | tuple[int, ...]) -> Fraction:
    return Fraction(correction_of_bits(bits), power3(sum(bits)))


def concatenate_correction(qa: int, qb: int, length_a: int, weight_b: int) -> int:
    """Exact correction of a concatenated binary parity word AB."""
    return power3(weight_b) * qa + (1 << length_a) * qb


def concatenate_memory(ma: Fraction, mb: Fraction, length_a: int, weight_a: int) -> Fraction:
    """Exact normalized memory M=q/3^d of a concatenated word AB.

    M(AB)=M(A)+(2^|A|/3^{wt(A)})M(B).  The scale factor is the inverse
    terminal block factor of A, hence lies between 1 and 2 for an admissible A.
    """
    return ma + Fraction(1 << length_a, power3(weight_a)) * mb


@dataclass(frozen=True)
class ChainBlock:
    order: int
    length: int
    bits: tuple[int, ...]


def chain_decompose(bits: list[int] | tuple[int, ...]) -> tuple[ChainBlock, ...]:
    """Cut after the leading 1 at descending ladder epochs/record lows."""
    bits = tuple(bits)
    if not bits or bits[0] != 1:
        raise ValueError("admissible chain words must start with bit 1")
    out: list[ChainBlock] = []
    i = 1
    while i < len(bits):
        if i == len(bits) - 1 and bits[i] == 0:
            out.append(ChainBlock(0, 1, (0,)))
            break
        weight = 0
        found = False
        for j in range(i, len(bits)):
            weight += bits[j]
            length = j - i + 1
            if power3(weight) < (1 << length):
                out.append(ChainBlock(weight, length, tuple(bits[i : j + 1])))
                i = j + 1
                found = True
                break
        if not found:
            raise ValueError("no descending ladder epoch found")
    return tuple(out)


def chain_orders(blocks: tuple[ChainBlock, ...]) -> tuple[int, ...]:
    return tuple(block.order for block in blocks if block.order)


def class_id_of_bits(bits: list[int] | tuple[int, ...]) -> tuple[int, int, int]:
    """Return (x,y,q) for the canonical least positive realizer of a binary word."""
    length = len(bits)
    weight = sum(bits)
    modulus = 1 << length
    q = correction_of_bits(bits)
    x = (-pow(power3(weight), -1, modulus) * q) % modulus or modulus
    y = (power3(weight) * x + q) // modulus
    return x, y, q


def concatenate_class_id(
    xa: int,
    ya: int,
    xb: int,
    length_a: int,
    length_b: int,
    weight_a: int,
) -> int:
    """Canonical class id of AB from prefix/suffix class data.

    Writing x=x_A+h2^|A|, the exact lift congruence is

        3^wt(A) h = x_B-y_A (mod 2^|B|).

    Thus concatenation is additive in correction memory but inverse-modular in
    class id: x_AB = x_A+2^|A|3^-wt(A)(x_B-y_A).
    """
    modulus_b = 1 << length_b
    lift = (pow(power3(weight_a), -1, modulus_b) * ((xb - ya) % modulus_b)) % modulus_b
    return (xa + (1 << length_a) * lift) % (1 << (length_a + length_b))


def rotated_split_class_id(
    xa: int,
    ya: int,
    xb: int,
    yb: int,
    length_a: int,
    length_b: int,
    weight_a: int,
    weight_b: int,
) -> int:
    """Canonical realizer of the cyclic rotation BA of a split word AB.

    The rotation is exactly the concatenation B A, so the general inverse-
    modular concatenation rule applies.  Equivalently,

        x_BA = x_B + 2^|B| h  (mod 2^(|A|+|B|)),
        3^wt(B) h = x_A-y_B  (mod 2^|A|).

    The parameter ya is accepted for symmetry and future use; the lift uses y_B.
    """
    del ya
    return concatenate_class_id(xb, yb, xa, length_b, length_a, weight_b)
