"""Inverse-freezing quantization and the harmful-rotation bootstrap."""

from __future__ import annotations

from fractions import Fraction

from cst import power3, sigma
from cst_small_seed_verify import zero_defect_correction

# Rozier--Terracol verification range used in the late-2026 literature.
RT_VERIFIED_SEED_BOUND = 28_000_000_000_000_000_000


def inverse_freeze_ceiling(r: int) -> Fraction:
    """Universal seed ceiling for a harmful inverse freeze of suffix weight r.

    If a suffix B has length s and weight r, inverse freezing means that the
    rotated seed maps exactly to the original seed x after B.  If the rotated
    seed is smaller than x, then

        (2^s-3^r)x < q_B.

    For weight r, the largest possible correction at fixed length s is

        2^(s-r)(3^r-2^r).

    At fixed r the resulting ratio is largest at the smallest s with
    2^s>3^r, namely bit_length(3^r).  This function returns that exact
    universal ceiling ratio.  A harmful seed is strictly below it.
    """
    if r < 1:
        raise ValueError("suffix weight must be positive")
    s = power3(r).bit_length()
    numerator = (1 << (s - r)) * (power3(r) - (1 << r))
    denominator = (1 << s) - power3(r)
    return Fraction(numerator, denominator)


def inverse_freeze_ceiling_max(rmax: int) -> Fraction:
    if rmax < 1:
        return Fraction(0)
    return max(inverse_freeze_ceiling(r) for r in range(1, rmax + 1))


def integer_strictly_below(value: Fraction) -> int:
    """Largest integer x with x<value."""
    return -((-value.numerator) // value.denominator) - 1


def tail_radius(n: int, seed_bound: Fraction) -> int:
    """Largest possible remaining odd weight of a harmful rotation.

    If x<=X, coefficient-positive forward endpoints are rigid whenever

        (3^d/2^k)(X+M0) < 3^r,

    where r is the remaining odd weight after the cut.  Hence a harmful
    rotation must satisfy the opposite inequality.  The returned integer is
    the largest such possible r.
    """
    d = n + 1
    k = sigma(n)
    q0 = zero_defect_correction(n)
    full_coefficient = Fraction(power3(d), 1 << k)
    memory_roof = Fraction(q0, power3(d))
    limit = full_coefficient * (seed_bound + memory_roof)
    r = 0
    power = 1
    while power * 3 <= limit:
        power *= 3
        r += 1
    return r


def inverse_bootstrap(n: int, iterations: int = 20) -> dict:
    """Compute the exact inverse-freeze bootstrap contraction for a layer."""
    d = n + 1
    k = sigma(n)
    gap = (1 << k) - power3(d)
    q0 = zero_defect_correction(n)
    initial = Fraction(q0, gap)
    x = initial
    rows = []
    for step in range(iterations):
        radius = tail_radius(n, x)
        ceiling = inverse_freeze_ceiling_max(radius) if radius else Fraction(0)
        rows.append(
            {
                "step": step,
                "seed_bound": str(x),
                "seed_bound_float": float(x),
                "tail_radius": radius,
                "inverse_ceiling": str(ceiling),
                "inverse_ceiling_float": float(ceiling),
                "integer_strictly_below_ceiling": integer_strictly_below(ceiling),
            }
        )
        if ceiling >= x or radius == 0:
            break
        if rows[-1]["integer_strictly_below_ceiling"] < 3:
            break
        x = ceiling
    initial_radius = tail_radius(n, initial)
    quantization_modulus = Fraction(1 << max(0, d - initial_radius), 1)
    return {
        "layer": n,
        "weight": d,
        "length": k,
        "initial_seed_roof": str(initial),
        "initial_seed_roof_float": float(initial),
        "initial_tail_radius": initial_radius,
        "quantization_modulus_over_roof": str(quantization_modulus / initial),
        "quantization_condition": quantization_modulus >= initial,
        "rows": rows,
        "terminal_inverse_ceiling": rows[-1]["inverse_ceiling"],
        "terminal_integer_strictly_below_ceiling": rows[-1]["integer_strictly_below_ceiling"],
        "rt_verified_seed_bound": RT_VERIFIED_SEED_BOUND,
        "terminal_below_rt_verification": rows[-1]["integer_strictly_below_ceiling"] < RT_VERIFIED_SEED_BOUND,
        "harmful_rotation_excluded_if_quantized": rows[-1]["integer_strictly_below_ceiling"] < RT_VERIFIED_SEED_BOUND,
    }
