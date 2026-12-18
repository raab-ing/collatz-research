"""Lattice-path geometry of coefficient-positive first-crossing words."""

from __future__ import annotations

from fractions import Fraction


def coefficient_prefixes(bits):
    """Exact coefficients 3^w_t/2^t after each prefix."""
    bits = tuple(bits)
    weight = 0
    out = []
    for t, bit in enumerate(bits, 1):
        weight += bit
        out.append(Fraction(3 ** weight, 1 << t))
    return tuple(out)


def is_coefficient_positive_first_crossing(bits) -> bool:
    """Whether every proper prefix coefficient is >=1 and the final one is <1."""
    values = coefficient_prefixes(bits)
    return bool(values) and all(v >= 1 for v in values[:-1]) and values[-1] < 1


def terminal_zero_run(bits) -> int:
    """Length of the terminal zero run."""
    count = 0
    for bit in reversed(tuple(bits)):
        if bit:
            break
        count += 1
    return count


def odd_weight_for_length(length: int):
    """Unique admissible odd weights among first-crossing words of a short length.

    This helper is brute force and intended for small audits/tests.
    """
    weights = set()
    for mask in range(1 << length):
        bits = tuple((mask >> (length - 1 - i)) & 1 for i in range(length))
        if is_coefficient_positive_first_crossing(bits):
            weights.add(sum(bits))
    return tuple(sorted(weights))


def admissible_odd_weight(length: int):
    """The unique possible odd weight for a first-crossing word of this length.

    Since the final crossing is necessarily on a zero bit, the penultimate
    coefficient lies in [1,2).  Therefore 2^(k-1) <= 3^d < 2^k.  Consecutive
    powers of three differ by a factor three, so at most one d can satisfy this
    inequality for a fixed length k.
    """
    if length < 1:
        raise ValueError("length must be positive")
    lower = 1 << (length - 1)
    upper = 1 << length
    for d in range(length + 1):
        if 3 ** d >= upper:
            break
        if lower <= 3 ** d:
            return d
    return None


def iter_first_crossing_words(length: int):
    """Generate first-crossing words by lattice-prefix pruning.

    The search keeps only the odd weight and current length, so it avoids the
    full 2^length binary cube.  Proper prefixes must have 3^w >= 2^t; the
    final prefix must have 3^w < 2^length.
    """
    if length < 1:
        raise ValueError("length must be positive")

    def rec(t: int, weight: int, prefix: tuple[int, ...]):
        if t == length:
            if 3 ** weight < (1 << length):
                yield prefix
            return
        for bit in (1, 0):
            nw = weight + bit
            nt = t + 1
            # Try the denser odd branch first; prune any proper prefix below the slope.
            if nt == length or 3 ** nw >= (1 << nt):
                yield from rec(nt, nw, prefix + (bit,))

    yield from rec(0, 0, ())


def count_first_crossing_words(length: int) -> int:
    """Number of generated first-crossing words of a length."""
    return sum(1 for _ in iter_first_crossing_words(length))


def suffix_coefficient(bits: tuple[int, ...] | list[int], start: int) -> tuple[int, int]:
    """Return (numerator, denominator) of a terminal suffix coefficient."""
    bits = tuple(bits)
    if not 0 <= start < len(bits):
        raise ValueError("suffix start out of range")
    suffix = bits[start:]
    return 3 ** sum(suffix), 1 << len(suffix)


def proper_terminal_suffixes_contract(bits: tuple[int, ...] | list[int]) -> bool:
    """Whether every proper terminal suffix has coefficient below one.

    For a coefficient-positive first-crossing word this is automatic:
    the suffix coefficient is rho/A_t, where rho<1 and A_t>=1.
    """
    bits = tuple(bits)
    return all(
        num < den
        for num, den in (suffix_coefficient(bits, start) for start in range(1, len(bits)))
    )
