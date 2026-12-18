"""Exact transition and defect-coordinate tools for coefficient-stopping classes.

This module is intentionally transparent rather than fast. It complements
``cst.py``: that module enumerates layers, while this one exposes the arithmetic
of individual parent-to-child transitions, positional deficits, odd-run
valuation constraints, and the exact reciprocal-product form of the affine
correction term.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import log2
from typing import Sequence

from cst import kappa, power3, sigma


def v2(x: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    if x == 0:
        raise ValueError("v2(0) is undefined")
    return (x & -x).bit_length() - 1


@dataclass(frozen=True)
class ChildTransition:
    """Exact data for one parent-to-child transition in the position tree."""

    n: int
    appended_position: int
    length_increment: int
    c: int
    h: int
    q: int
    carry: int
    x: int
    y: int


def child_transition(n: int, x: int, y: int, appended_position: int) -> ChildTransition:
    """Compute the canonical child pair from a canonical parent pair.

    Let M=2^sigma(n), P=3^(n+1), and let the child length increase be
    d=sigma(n+1)-sigma(n). If c in [0,M) solves

        3P c + 2^j = 0 (mod M)

    and H=(3P c+2^j)/M, there is a unique q in [0,2^d) for which
    H+3Pq+3y is divisible by 2^d. Putting z=x+c+qM and r=1 when z>=2^dM
    (otherwise r=0), the child canonical pair is

        x' = z-r2^dM,
        y' = (H+3Pq+3y)/2^d-r3P.

    The proof is direct substitution into the parent affine equation. Tests
    compare it against independent modular inversion for every child in low
    layers.
    """
    if n < 1:
        raise ValueError("n must be at least 1")
    modulus = 1 << sigma(n)
    power = power3(n + 1)
    child_modulus = 1 << sigma(n + 1)
    length_increment = sigma(n + 1) - sigma(n)
    base = 1 << length_increment

    inverse_child_power = pow(3 * power, -1, modulus)
    c = (-(1 << appended_position) * inverse_child_power) % modulus
    if (3 * power * c + (1 << appended_position)) % modulus:
        raise AssertionError("internal inconsistency in c")
    h = (3 * power * c + (1 << appended_position)) // modulus

    residues = [
        q
        for q in range(base)
        if (h + 3 * power * q + 3 * y) % base == 0
    ]
    if len(residues) != 1:
        raise AssertionError(f"expected one q residue, got {residues}")
    q = residues[0]

    z = x + c + q * modulus
    carry = int(z >= child_modulus)
    child_x = z - carry * child_modulus
    child_y = (h + 3 * power * q + 3 * y) // base - carry * 3 * power
    return ChildTransition(
        n=n,
        appended_position=appended_position,
        length_increment=length_increment,
        c=c,
        h=h,
        q=q,
        carry=carry,
        x=child_x,
        y=child_y,
    )


def positional_deficits(positions: Sequence[int]) -> tuple[int, ...]:
    """Return s_i=kappa(i-1)-alpha_i for zero-based odd positions alpha_i."""
    return tuple(kappa(i - 1) - alpha for i, alpha in enumerate(positions, start=1))


def deficit_increments(positions: Sequence[int]) -> tuple[int, ...]:
    """Return successive positional-deficit differences.

    If g_i=alpha_{i+1}-alpha_i is the internal odd-position gap, then

        s_{i+1}-s_i = (kappa(i)-kappa(i-1))-g_i.

    The kappa increment is always 1 or 2, so a deficit can increase by at
    most one at a time. Larger position gaps make it decrease. This is the
    elementary ballot-like structure behind the deficit series.
    """
    deficits = positional_deficits(positions)
    return tuple(b - a for a, b in zip(deficits, deficits[1:]))


def normalized_memory(additive_sum: int, weight: int) -> Fraction:
    """The normalized correction term M_w=q_w/3^weight."""
    return Fraction(additive_sum, power3(weight))


def deficit_memory_approximation(positions: Sequence[int]) -> float:
    """Evaluate the positional-deficit series for q/3^d as a float.

    If alpha=log_2 3 and s_i=kappa(i-1)-alpha_i, then

        q/3^d = (1/3) sum_i 2^(-s_i-{(i-1)alpha}).

    The identity is exact over the reals. This function is only a numerical
    cross-check, not a certified irrational computation.
    """
    alpha = log2(3.0)
    total = 0.0
    for i, deficit in enumerate(positional_deficits(positions), start=1):
        frac = ((i - 1) * alpha) % 1.0
        total += 2.0 ** (-deficit - frac)
    return total / 3.0


def parity_word(positions: Sequence[int], length: int) -> tuple[int, ...]:
    """Return binary parity bits of the given length from zero-based positions."""
    pos = set(positions)
    return tuple(int(i in pos) for i in range(length))


def odd_run_lengths(bits: Sequence[int]) -> tuple[int, ...]:
    """Lengths of maximal runs of ones."""
    runs: list[int] = []
    current = 0
    for bit in bits:
        if bit:
            current += 1
        elif current:
            runs.append(current)
            current = 0
    if current:
        runs.append(current)
    return tuple(runs)


def even_run_lengths(bits: Sequence[int]) -> tuple[int, ...]:
    """Lengths of maximal runs of zeroes within the finite word."""
    runs: list[int] = []
    current = 0
    for bit in bits:
        if not bit:
            current += 1
        elif current:
            runs.append(current)
            current = 0
    if current:
        runs.append(current)
    return tuple(runs)


def accelerated_step(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


@dataclass(frozen=True)
class ProductIdentity:
    endpoint: int
    coefficient: Fraction
    reciprocal_product: Fraction
    normalized_memory: Fraction
    product_memory: Fraction
    affine_consistent: bool
    memory_consistent: bool


def reciprocal_product_identity(
    x: int,
    bits: Sequence[int],
    additive_sum: int,
) -> ProductIdentity:
    """Check the exact product form of the normalized memory.

    At an odd input z,

        T(z)=(3z+1)/2=(3z/2)(1+1/(3z)).

    Therefore, if Q is the product of (1+1/(3z)) over odd inputs and
    rho=3^d/2^k, the endpoint is rho x Q. Comparison with rho(x+M_w)
    gives the exact identity M_w=x(Q-1).
    """
    weight = sum(bits)
    length = len(bits)
    coefficient = Fraction(power3(weight), 1 << length)
    product = Fraction(1)
    value = x
    for _ in bits:
        if value % 2:
            product *= 1 + Fraction(1, 3 * value)
        value = accelerated_step(value)
    memory = normalized_memory(additive_sum, weight)
    product_memory = x * (product - 1)
    return ProductIdentity(
        endpoint=value,
        coefficient=coefficient,
        reciprocal_product=product,
        normalized_memory=memory,
        product_memory=product_memory,
        affine_consistent=Fraction(value, x) == coefficient * product,
        memory_consistent=memory == product_memory,
    )


@dataclass(frozen=True)
class ValuationRunCheck:
    odd_runs: tuple[int, ...]
    even_runs: tuple[int, ...]
    observed_odd_valuations: tuple[int, ...]
    observed_even_valuations: tuple[int, ...]
    matches: bool


def valuation_run_check(x: int, positions: Sequence[int], length: int) -> ValuationRunCheck:
    """Compare word runs with exact 2-adic valuation constraints.

    At the start x_i of an odd run of length ell, exactness means
    2^ell || x_i+1. At the start of an internal even run of length v,
    exactness means v2(x_i)=v. The terminal zero tail may be a prefix of a
    longer even run, so only a lower bound is required there.
    """
    bits = parity_word(positions, length)
    expected_odd = odd_run_lengths(bits)
    expected_even = even_run_lengths(bits)
    observed_odd: list[int] = []
    observed_even: list[int] = []

    value = x
    cursor = 0
    ok = True
    while cursor < length:
        if bits[cursor]:
            run = 0
            while cursor + run < length and bits[cursor + run]:
                run += 1
            valuation = v2(value + 1)
            observed_odd.append(valuation)
            if valuation != run:
                ok = False
            for _ in range(run):
                value = accelerated_step(value)
            cursor += run
        else:
            run = 0
            while cursor + run < length and not bits[cursor + run]:
                run += 1
            valuation = v2(value)
            observed_even.append(valuation)
            terminal = cursor + run == length
            if terminal:
                if valuation < run:
                    ok = False
            elif valuation != run:
                ok = False
            for _ in range(run):
                value = accelerated_step(value)
            cursor += run

    return ValuationRunCheck(
        odd_runs=expected_odd,
        even_runs=expected_even,
        observed_odd_valuations=tuple(observed_odd),
        observed_even_valuations=tuple(observed_even),
        matches=ok
        and tuple(observed_odd) == expected_odd
        and len(observed_even) == len(expected_even),
    )
