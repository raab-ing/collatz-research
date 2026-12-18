"""Correction-product and CRT placement-floor analysis.

This module combines two exact mechanisms:

  * compression of the reciprocal correction product over maximal odd runs;
  * incoming-history/outgoing-run CRT congruences for those run starts.

It is an analysis framework, not a proof: the user supplies the lower bound
that a hypothesized orbit architecture would force interior starts to exceed.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from cst_history_packing import run_placements, positions_of_ones


def accelerated_step(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def positions_to_bits(positions, length: int) -> tuple[int, ...]:
    bits = [0] * length
    for position in positions:
        bits[position] = 1
    return tuple(bits)


def affine_orbit_values(seed: int, length: int) -> tuple[int, ...]:
    values = [seed]
    for _ in range(length):
        values.append(accelerated_step(values[-1]))
    return tuple(values)


def compressed_run_factor(run_length: int, x) -> Fraction:
    """Correction factor contributed by one maximal odd run of length ell.

    For odd inputs x=x0,...,x_{ell-1} in one run,

        prod_j (1+1/(3 x_j)) = 1+(1-(2/3)^ell)/x.

    The argument x may be an integer or Fraction, which is useful for relaxed
    candidate seeds as well as integral orbits.
    """
    x = Fraction(x)
    return 1 + (1 - Fraction(2, 3) ** run_length) / x


def reciprocal_product(bits, values) -> Fraction:
    """Exact product of 1+1/(3z) over odd inputs in a parity word."""
    product = Fraction(1)
    for position in positions_of_ones(bits):
        product *= 1 + Fraction(1, 3 * values[position])
    return product


def run_compressed_product(bits, values) -> Fraction:
    """Exact correction product grouped by maximal odd-run starts."""
    product = Fraction(1)
    starts = dict()
    i = 0
    while i < len(bits):
        if not bits[i]:
            i += 1
            continue
        j = i
        while j < len(bits) and bits[j]:
            j += 1
        # As in history packing, only certified completed runs have a known
        # maximal length. A terminal truncated run is not compressed by its
        # visible length.
        if j < len(bits):
            starts[i] = j - i
        i = j
    for start, length in starts.items():
        product *= compressed_run_factor(length, values[start])
    return product


@dataclass(frozen=True)
class PlacementFloor:
    start: int
    run_length: int
    residue: int
    stride: int
    floor: int
    actual: int | None
    margin: int | None


def strict_floor(residue: int, stride: int, bound) -> int:
    """Least integer in the CRT class strictly greater than bound."""
    x = Fraction(bound)
    # Integer division of Fractions is exact floor division.
    n = (x - residue) // stride + 1
    return residue + int(n) * stride


def placement_floors(bits, values, depth: int, bound) -> tuple[PlacementFloor, ...]:
    """CRT floors strictly above a supplied lower bound.

    `values` may be None if only congruence data are desired.
    """
    result = []
    for placement in run_placements(bits, depth):
        floor = strict_floor(placement.residue, placement.stride, bound)
        actual = None if values is None else values[placement.start]
        margin = None if actual is None else actual - floor
        result.append(
            PlacementFloor(
                start=placement.start,
                run_length=placement.run_length,
                residue=placement.residue,
                stride=placement.stride,
                floor=floor,
                actual=actual,
                margin=margin,
            )
        )
    return tuple(result)


def individual_floor_product_ceiling(bits, depth: int, bound) -> Fraction:
    """Largest possible run product if every run start exceeds `bound`.

    The compressed run factor decreases as its start increases, so replacing
    each start by the first CRT term strictly above the bound gives an upper
    ceiling. This uses individual floors only; it does not yet enforce that
    distinct starts in one CRT class occupy distinct progression terms.
    """
    product = Fraction(1)
    for floor in placement_floors(bits, None, depth, bound):
        product *= compressed_run_factor(floor.run_length, floor.floor)
    return product


def first_floor_product_ceiling(bits, depth: int, seed: int) -> Fraction:
    """CRT upper ceiling for the correction product of a first-crossing class.

    Proper prefixes of a first-crossing word have coefficient ratio >1. Hence
    every interior orbit value exceeds the seed. The initial odd run starts at
    exactly the seed and is kept exact; every later maximal-run start is
    replaced by the first integer in its CRT class strictly above the seed.
    Because run factors decrease with the start value, this is an upper bound
    on every compatible correction product using individual placement floors.
    """
    product = Fraction(1)
    for placement in run_placements(bits, depth):
        if placement.start == 0:
            product *= compressed_run_factor(placement.run_length, seed)
        else:
            floor = strict_floor(placement.residue, placement.stride, seed)
            product *= compressed_run_factor(placement.run_length, floor)
    return product


def non_descent_threshold(length: int, weight: int) -> Fraction:
    """Correction-product threshold Q >= 2^k/3^d needed for y>=x."""
    return Fraction(1 << length, pow(3, weight))


@dataclass(frozen=True)
class PackingLift:
    start: int
    actual: int
    floor: int
    stride: int
    lift: int


def packing_lifts(bits, values, depth: int, seed: int) -> tuple[PackingLift, ...]:
    """CRT lift multiplicities of noninitial maximal-run starts.

    The initial run is omitted because it starts exactly at the seed. For each
    later start, actual=floor+lift*stride; first-term packing means lift=0.
    """
    result = []
    for floor in placement_floors(bits, values, depth, seed):
        if floor.start == 0:
            continue
        if floor.actual is None:
            raise ValueError("actual values are required")
        difference = floor.actual - floor.floor
        if difference % floor.stride:
            raise AssertionError("actual orbit value is not in its CRT class")
        result.append(
            PackingLift(
                start=floor.start,
                actual=floor.actual,
                floor=floor.floor,
                stride=floor.stride,
                lift=difference // floor.stride,
            )
        )
    return tuple(result)


def packing_summary(bits, values, depth: int, seed: int) -> dict[str, object]:
    lifts = packing_lifts(bits, values, depth, seed)
    return {
        "run_count": len(lifts),
        "zero_lift_count": sum(item.lift == 0 for item in lifts),
        "total_lift": sum(item.lift for item in lifts),
        "max_lift": max((item.lift for item in lifts), default=0),
        "weighted_lift_stride": sum(item.lift * item.stride for item in lifts),
        "lifts": lifts,
    }


@dataclass(frozen=True)
class FirstTermGap:
    start: int
    affine_numerator_power: int
    affine_correction: int
    position_power: int
    actual_increment: int
    crt_distance: int
    stride: int
    is_first_term: bool


def prefix_affine_data(bits, position: int) -> tuple[int, int, int]:
    """Return (3^d, C, 2^position) for x_position=(3^d x+C)/2^position."""
    weight = 0
    correction = 0
    for t in range(position):
        if bits[t]:
            correction = 3 * correction + (1 << t)
            weight += 1
    return pow(3, weight), correction, 1 << position


def first_term_gaps(bits, values, depth: int, seed: int) -> tuple[FirstTermGap, ...]:
    """Exact affine-floor equations for first-term packing.

    If G=(a-x) mod^* L is the distance from the seed x to the next term of a
    CRT class (using L rather than 0), then first-term packing is exactly

        x_i-x=G.

    The left side is the real orbit increment; the right side is purely
    congruential. This is the sharpest local form of complementarity.
    """
    result = []
    for placement in run_placements(bits, depth):
        if placement.start == 0:
            continue
        power3_prefix, correction, power2_position = prefix_affine_data(bits, placement.start)
        actual_increment = values[placement.start] - seed
        residue = (placement.residue - seed) % placement.stride
        crt_distance = residue if residue else placement.stride
        result.append(
            FirstTermGap(
                start=placement.start,
                affine_numerator_power=power3_prefix,
                affine_correction=correction,
                position_power=power2_position,
                actual_increment=actual_increment,
                crt_distance=crt_distance,
                stride=placement.stride,
                is_first_term=actual_increment == crt_distance,
            )
        )
    return tuple(result)
