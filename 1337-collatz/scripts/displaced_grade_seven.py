"""Enumerate grade-seven synchronized prefixes to (b, 9*b+8)."""

from fractions import Fraction
from itertools import combinations
import json


def shadow_step(x):
    odd = x.numerator & 1
    return (3 * x + 1 if odd else x) / 2, odd


def offset_positions(offset, rank, clock):
    positions = []
    for power in range(rank - 1, -1, -1):
        if offset <= 0:
            return None
        i = (offset & -offset).bit_length() - 1
        if i >= clock or (positions and i <= positions[-1]):
            return None
        offset -= (3 ** power) << i
        positions.append(i)
    return positions if offset == 0 else None


def word(positions, clock):
    return "".join("1" if i in positions else "0" for i in range(clock))


def run():
    rank = 7
    modulus = 3 ** rank
    z, q = Fraction(1, 9), 0
    next_odd_caps = []
    for t in range(14):
        phase = z - Fraction(3 ** q, 27)
        if phase == 0:
            next_odd_caps.append(None)
        else:
            odds = clock = 0
            while odds <= rank - q:
                phase, odd = shadow_step(phase)
                odds += odd
                clock += 1
            next_odd_caps.append(clock)
        z, odd = shadow_step(z)
        q += odd

    cap = max(23, 7 + max(t + d - 1 for t, d in enumerate(next_odd_caps)
                          if d is not None))
    rows, candidates, affine_pass = [], 0, 0
    for h in range(rank, cap + 1):
        scale = 1 << h
        for d in combinations(range(1, h + 1), rank):
            if h - d[-1] > 13:
                continue
            if d[-1] >= 11 and (d[:5] != (1, 2, 3, 4, 5) or d[5] not in (6, 7)):
                continue
            candidates += 1
            right = sum((3 ** i) << (h - j) for i, j in enumerate(d))
            n = right - 8 * scale - modulus
            if n < 0 or n % 9:
                continue
            affine_pass += 1
            left = n // 9
            positions = offset_positions(left, rank, h)
            if positions is None:
                continue
            b = (left * pow(scale, -1, modulus)) % modulus or modulus
            x = (scale * b - left) // modulus
            if x <= 0:
                b, x = b + modulus, x + scale
            rows.append({
                "clock": h, "target": b, "start": x, "left_offset": left,
                "left_word": word(positions, h),
                "right_word": word({h - j for j in d}, h),
            })
    return {
        "grade": rank, "modulus": modulus, "clock_bound": cap,
        "first_excess_odd_clocks_by_leading_even_count": next_odd_caps,
        "candidate_right_words": candidates, "affine_offset_pass": affine_pass,
        "rows": rows,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
