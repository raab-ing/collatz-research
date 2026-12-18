"""Backward automaton for exact fractional beta margins."""

from __future__ import annotations


def reverse_margin_step(z_next: int, bit: int, digit: int, gap: int) -> int:
    """Invert z'=(3^b z-eD)/2 exactly.

    The inverse is z=(2z'+eD)/3^b.  On odd bits the numerator must be
    divisible by three, a major quantization constraint.
    """
    numerator = 2 * int(z_next) + int(digit) * int(gap)
    denominator = 3 if bit else 1
    if numerator % denominator:
        raise ValueError("reverse margin divisibility obstruction")
    return numerator // denominator


def reverse_margin_orbit(bits, digits, z_end: int, gap: int) -> tuple[int, ...]:
    """Propagate a prescribed digit vector backward around a margin orbit.

    Input bits/digits are in forward order.  The returned tuple is also in
    forward order and ends at z_end.  It raises ValueError if any reverse
    divisibility condition fails.
    """
    bits = tuple(bits)
    digits = tuple(digits)
    if len(bits) != len(digits):
        raise ValueError("bits and digits must have equal length")
    margins = [0] * (len(bits) + 1)
    margins[-1] = int(z_end)
    current = int(z_end)
    for t in range(len(bits) - 1, -1, -1):
        current = reverse_margin_step(current, bits[t], digits[t], gap)
        margins[t] = current
    return tuple(margins)


def enumerate_reverse_margin_orbits(bits, z_end: int, gap: int, bound: int | None = None):
    """Enumerate backward digit/margin paths ending at z_end.

    If bound is supplied, intermediate margins are pruned to -bound<z<bound,
    corresponding to the certified unit-interval regime.  This exact enumerator
    is intended for sparse terminal suffixes, not unrestricted long words.
    """
    bits = tuple(bits)
    states = {int(z_end): ((),)}
    for bit in reversed(bits):
        digits = (-1, 0) if bit == 0 else (-1, 0, 1, 2)
        new = {}
        for znext, paths in states.items():
            for digit in digits:
                try:
                    zprev = reverse_margin_step(znext, bit, digit, gap)
                except ValueError:
                    continue
                if bound is not None and not (-bound < zprev < bound):
                    continue
                for path in paths:
                    key = zprev
                    new.setdefault(key, []).append((digit,) + path)
        states = {z: tuple(rows) for z, rows in new.items()}
    out = []
    for zstart, paths in states.items():
        for digits in paths:
            out.append({"digits": digits, "initial_margin": zstart, "final_margin": z_end})
    return tuple(out)


def unit_interval_residue_pair(value: int, gap: int) -> tuple[int, ...]:
    """Represent a modular margin residue inside (-D,D).

    Reverse margins are unique modulo D because the digit term is a multiple of
    D.  Consequently there are at most two unit-interval representatives: the
    least nonnegative residue r and, when nonzero, its negative shift r-D.
    """
    r = int(value) % int(gap)
    if r == 0:
        return (0,)
    return (r, r - int(gap))
