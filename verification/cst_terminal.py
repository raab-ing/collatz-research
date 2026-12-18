"""Unified terminal-branch diagnostics for cyclic rotation necklaces."""

from __future__ import annotations

from cst import power3
from cst_necklace import necklace_realizers
from cst_wrap import (
    margin_wrap_step,
    terminal_zero_digit_stats,
    trailing_zero_run_stats,
    wrap_digits,
)


def vp(x: int, p: int) -> int:
    x = abs(x)
    c = 0
    while x and x % p == 0:
        x //= p
        c += 1
    return c


def terminal_branch_report(bits: tuple[int, ...] | list[int]) -> dict:
    """Return terminal zero-run, final-odd, and margin-valuation diagnostics."""
    bits = tuple(bits)
    rows = necklace_realizers(bits)
    digits = wrap_digits(bits)
    zstats = trailing_zero_run_stats(bits)
    tstats = terminal_zero_digit_stats(bits)
    x0, y0 = rows[0].x, rows[0].y
    signed_z = x0 - y0
    gap = y0 - x0
    p = zstats["last_odd"]
    E = zstats["zero_run_length"]
    ep = digits[p] if p >= 0 else 0
    exact_zero_run = zstats["last_nonzero_zero_run_position"] is None
    exact_doubling = exact_zero_run and rows[p + 1].x == (1 << E) * x0
    if ep == 0:
        branch = "exact-inverse"
    elif ep > 0:
        branch = "isolated-modular"
    else:
        branch = "negative-terminal"
    # Validate terminal margin formula in the isolated positive-digit branch.
    terminal_formula = None
    if ep in (1, 2):
        z = signed_z
        k = len(bits)
        weight = sum(bits)
        zpre = None
        for t, digit in enumerate(digits):
            if t == p:
                zpre = z
            z = margin_wrap_step(z, bits[t], digit, k, weight)
        D = (1 << k) - power3(weight)
        predicted_pre = (ep * D - (1 << (E + 1)) * gap) // 3
        terminal_formula = {
            "z_pre": zpre,
            "predicted_z_pre": predicted_pre,
            "matches": zpre == predicted_pre,
            "z_post": zpre is not None and margin_wrap_step(zpre, 1, ep, k, weight),
            "predicted_z_post": -(1 << E) * gap,
        }
    return {
        "x": x0,
        "y": y0,
        "gap_y_minus_x": gap,
        "gap_mod3": gap % 3,
        "gap_v2": vp(gap, 2),
        "gap_v3": vp(gap, 3),
        "final_odd_position": p,
        "trailing_zero_count": E,
        "final_odd_digit": ep,
        "branch": branch,
        "exact_zero_run": exact_zero_run,
        "exact_doubling": exact_doubling,
        "doubling_value": rows[p + 1].x if p + 1 < len(rows) else rows[0].x,
        "expected_doubling_value": (1 << E) * x0,
        "digit_zero_iff_gap_divisible_by_3": (ep == 0) == (gap % 3 == 0),
        "last_nonzero_digit_position": tstats["last_nonzero"],
        "terminal_tail_odd_weight": tstats["tail_odd_weight"],
        "terminal_formula": terminal_formula,
    }
