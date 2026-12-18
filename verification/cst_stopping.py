"""Ordinary stopping-time consequences of coefficient positivity."""

from __future__ import annotations


def accelerated(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def trajectory_values(x: int, length: int) -> tuple[int, ...]:
    """The first length+1 accelerated-Collatz values, including x."""
    rows = [int(x)]
    for _ in range(length):
        rows.append(accelerated(rows[-1]))
    return tuple(rows)


def survives_word(x: int, bits) -> bool:
    """Whether proper-prefix trajectory values never drop below x."""
    values = trajectory_values(x, len(tuple(bits)))
    return all(v >= x for v in values[:-1])
