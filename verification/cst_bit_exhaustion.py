"""Bit-exhaustion carry-quotient duality for dyadic shells.

For y0 in [2^K,2^(K+1)), write y0=2^K+u and let (a,C) be the weight and
affine correction of its length-K parity word. Then

    T^K(y0)=3^a+(3^a u+C)/2^K.

Moreover, the upper digits of the unique lift of the inverse congruence
control the endpoint modulo higher powers of two. This module implements that
identity independently in exact integer arithmetic.
"""

from __future__ import annotations

from dataclasses import dataclass


def accelerated_step(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def word_affine(bits) -> tuple[int, int]:
    """Return (weight, correction) for binary input-parity bits.

    Correction recurrence: C'=3C+2^t when a one is appended at zero-based
    position t, and C'=C for a zero.
    """
    weight = 0
    correction = 0
    for t, bit in enumerate(bits):
        if bit:
            correction = 3 * correction + (1 << t)
            weight += 1
    return weight, correction


@dataclass(frozen=True)
class BitExhaustionData:
    y0: int
    K: int
    M: int
    u: int
    weight: int
    correction: int
    quotient: int
    endpoint: int
    lifted_u: int
    upper_digits: int
    modular_endpoint: int
    modular_rhs: int


def bit_exhaustion_data(y0: int, K: int, M: int) -> BitExhaustionData:
    """Compute and validate the carry-quotient/upper-digit identity."""
    if K < 1 or M < 1:
        raise ValueError("K and M must be positive")
    if not (1 << K) <= y0 < (1 << (K + 1)):
        raise ValueError("require 2^K <= y0 < 2^(K+1)")

    value = y0
    bits = []
    for _ in range(K):
        bits.append(value & 1)
        value = accelerated_step(value)
    weight, correction = word_affine(bits)
    modulus = 1 << K
    u = y0 - modulus
    numerator = pow(3, weight) * u + correction
    if numerator % modulus:
        raise AssertionError("base carry divisibility failed")
    quotient = numerator // modulus
    endpoint = value
    if endpoint != pow(3, weight) + quotient:
        raise AssertionError("endpoint affine decomposition failed")

    lifted_modulus = 1 << (K + M)
    inverse = pow(pow(3, weight, lifted_modulus), -1, lifted_modulus)
    lifted_u = (-correction * inverse) % lifted_modulus
    if lifted_u % modulus != u:
        raise AssertionError("lifted congruence does not extend base residue")
    upper_digits = lifted_u >> K

    # The lift divisibility is equivalent to
    # quotient+3^weight*upper_digits=0 (mod 2^M).
    upper_modulus = 1 << M
    if (quotient + pow(3, weight) * upper_digits) % upper_modulus:
        raise AssertionError("upper-digit carry congruence failed")
    modular_endpoint = endpoint % upper_modulus
    modular_rhs = (pow(3, weight) * (1 - upper_digits)) % upper_modulus
    if modular_endpoint != modular_rhs:
        raise AssertionError("endpoint upper-digit identity failed")

    return BitExhaustionData(
        y0=y0,
        K=K,
        M=M,
        u=u,
        weight=weight,
        correction=correction,
        quotient=quotient,
        endpoint=endpoint,
        lifted_u=lifted_u,
        upper_digits=upper_digits,
        modular_endpoint=modular_endpoint,
        modular_rhs=modular_rhs,
    )
