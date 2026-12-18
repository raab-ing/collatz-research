"""Small-seed verification of coefficient-stopping descent.

For zero-defect correction q0, every admissible correction obeys q<=q0.
Since non-descent is exactly q>=Dx, any non-descending least realizer must
satisfy x<=q/D<=q0/D. This quotient is small even on sharp semiconvergent
layers. It is therefore enough to scan odd seeds up to that exact bound and
compute their accelerated parity words directly.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from cst import kappa, power3, sigma


@dataclass(frozen=True)
class SeedWord:
    seed: int
    endpoint: int
    positions: tuple[int, ...]
    first_crossing: bool

    @property
    def descends(self) -> bool:
        return self.endpoint < self.seed


def accelerated_step(value: int) -> int:
    return value // 2 if value % 2 == 0 else (3 * value + 1) // 2


def accelerated_seed_word(seed: int, length: int) -> SeedWord:
    value = seed
    positions: list[int] = []
    bits: list[int] = []
    for t in range(length):
        bit = value & 1
        bits.append(bit)
        if bit:
            positions.append(t)
        value = accelerated_step(value)

    weight = 0
    first = True
    for t, bit in enumerate(bits, 1):
        weight += bit
        if t < length and power3(weight) < (1 << t):
            first = False
            break
    if first and power3(weight) >= (1 << length):
        first = False
    return SeedWord(seed, value, tuple(positions), first)


def zero_defect_correction(n: int) -> int:
    """Return the zero-defect correction using its exact linear recurrence.

    If Q(d) is the roof correction at weight d, then

        Q(d) = 3 Q(d-1) + 2^floor((d-1) log2 3),

    because floor((d-1) log2 3) is one less than the bit length of 3^(d-1).
    This recurrence avoids constructing exponentially many large summands and
    is exactly equivalent to the positional sum.
    """
    weight = n + 1
    q = 0
    power_of_three = 1
    for _ in range(1, weight + 1):
        q = 3 * q + (1 << (power_of_three.bit_length() - 1))
        power_of_three *= 3
    return q


def non_descent_seed_bound(n: int) -> Fraction:
    """Exact upper bound q0/D on any non-descending least realizer."""
    weight = n + 1
    length = sigma(n)
    denominator = (1 << length) - power3(weight)
    return Fraction(zero_defect_correction(n), denominator)


def zero_defect_memory_linear_bound(n: int) -> Fraction:
    """The simple exact termwise upper bound M0 < 2(n+1)/3."""
    return Fraction(2 * (n + 1), 3)


def scan_small_seeds_pruned(n: int, bound=None) -> tuple[list[SeedWord], Fraction]:
    """Fast pruned equivalent of scan_small_seeds.

    A prefix can be discarded when its coefficient ratio has already crossed,
    when it has too many odd bits, or when even all remaining positions cannot
    supply the required weight. These are necessary-condition prunes only, so
    the scan remains exhaustive over the seed interval.
    """
    if bound is None:
        bound = non_descent_seed_bound(n)
    length = sigma(n)
    target = n + 1
    bitlengths = [power3(w).bit_length() for w in range(target + 2)]
    ceiling = int(bound) + 1
    hits: list[SeedWord] = []
    for seed in range(1, ceiling + 1, 2):
        value = seed
        weight = 0
        positions: list[int] = []
        possible = True
        for t in range(length):
            bit = value & 1
            weight += bit
            if bit:
                positions.append(t)
            prefix_length = t + 1
            if (
                weight > target
                or weight + (length - prefix_length) < target
                or (prefix_length < length and bitlengths[weight] <= prefix_length)
            ):
                possible = False
                break
            value = accelerated_step(value)
        if (
            possible
            and weight == target
            and bitlengths[weight] <= length
        ):
            hits.append(SeedWord(seed, int(value), tuple(positions), True))
    return hits, bound


def scan_small_seeds(n: int, bound=None) -> tuple[list[SeedWord], Fraction]:
    if bound is None:
        bound = non_descent_seed_bound(n)
    length = sigma(n)
    weight = n + 1
    ceiling = int(bound) + 1
    hits: list[SeedWord] = []
    for seed in range(1, ceiling + 1, 2):
        word = accelerated_seed_word(seed, length)
        if len(word.positions) == weight and word.first_crossing:
            hits.append(word)
    return hits, bound
