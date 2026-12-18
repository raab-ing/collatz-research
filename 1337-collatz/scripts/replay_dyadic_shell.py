"""Replay the dyadic shell construction on every eligible odd input at k=12..22."""

from collections import Counter
import json


def inverse_steps(m, lower):
    u = 3 * m + 1
    # The least e with 2**e * u > 9 * lower.
    e = (9 * lower // u).bit_length()
    scaled = u << e
    b = next(b for b in range(1, 7) if (scaled - (1 << b) - 3) % 9 == 0)
    y = (scaled - (1 << b) - 3) // 9
    v = (3 * y + 1) >> b
    if not (7 <= e <= 12 and (e - b) % 2 == 0 and lower <= y < 2 * lower):
        raise ArithmeticError((lower, m, e, b, y))
    if not (y % 2 and v % 2 and 3 * y + 1 == v << b and 3 * v + 1 == u << (e - b)):
        raise ArithmeticError((m, y, v, u))
    return y


def replay():
    shells = []
    for k in range(12, 23):
        lower = 1 << k
        first_odd = (lower // 1024) | 1
        images = Counter(inverse_steps(m, lower) for m in range(first_odd, lower // 32, 2))
        shells.append({
            "k": k,
            "input_count": sum(images.values()),
            "distinct_outputs": len(images),
            "maximum_multiplicity": max(images.values()),
        })
    return {"shells": shells, "total_inputs": sum(row["input_count"] for row in shells)}


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
