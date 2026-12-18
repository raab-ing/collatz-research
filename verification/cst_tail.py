"""Exact odd-tail localization bounds from the rotation-margin identity."""

from __future__ import annotations

from cst import power3, sigma
from cst_small_seed_verify import zero_defect_correction


def ascent_margin_roof(n: int) -> int:
    """Integer upper bound floor(q0/2^k) for y-x of a non-descender."""
    k = sigma(n)
    return zero_defect_correction(n) // (1 << k)


def safe_consumed_weight(n: int) -> int:
    """Largest w with 3^w*floor(q0/2^k) < D.

    If a hypothetical non-descender has consumed at most w odd bits before a
    rotation, then every strictly positive integral uplift forces descent of
    that rotation.  Dangerous non-descending positive uplifts can therefore
    occur only after more than w odd bits have been consumed.
    """
    d = n + 1
    k = sigma(n)
    gap = (1 << k) - power3(d)
    bound = ascent_margin_roof(n)
    w = 0
    while w + 1 <= d and power3(w + 1) * bound < gap:
        w += 1
    return w


def rigid_consumed_weight(n: int) -> int:
    """Largest w with 3^w*q0 < D*3^d.

    For a hypothetical non-descender, the exact small-seed roof x<=q0/D and
    memory roof M<=q0/3^d imply that the forward endpoint before such a split
    is below 2^(k-t).  The rotation realizer is therefore a nonnegative lift
    of that forward endpoint and cannot wrap below it.  Any harmful downward
    modular rotation must occur after more than this many odd bits have been
    consumed.
    """
    d = n + 1
    k = sigma(n)
    gap = (1 << k) - power3(d)
    q0 = zero_defect_correction(n)
    limit = gap * power3(d)
    w = 0
    while w + 1 <= d and power3(w + 1) * q0 < limit:
        w += 1
    return w


def tail_localization(n: int) -> dict:
    d = n + 1
    safe = safe_consumed_weight(n)
    return {
        "layer": n,
        "weight": d,
        "length": sigma(n),
        "ascent_margin_roof": ascent_margin_roof(n),
        "safe_consumed_weight": safe,
        "remaining_odd_tail_bound": d - safe,
        "rigid_consumed_weight": rigid_consumed_weight(n),
        "rigid_remaining_odd_tail_bound": d - rigid_consumed_weight(n),
    }
