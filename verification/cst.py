"""Coefficient-stopping-time layers and admissible parity-vector analysis.

This module implements the odd-position tree described by Terras's stopping-time
analysis.  A vector in A_n has odd positions

    0 = alpha_1 < ... < alpha_{n+1},   alpha_{i+1} <= kappa(i),

where kappa(i)=floor(i log_2 3).  These vectors exactly describe the residue
classes whose coefficient stopping time is sigma_n=kappa(n+1)+1.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Iterator, Sequence


@lru_cache(maxsize=None)
def power3(i: int) -> int:
    return 3**i


@lru_cache(maxsize=None)
def kappa(i: int) -> int:
    """Return floor(i*log_2 3) using exact integer arithmetic."""
    if i < 0:
        raise ValueError("i must be nonnegative")
    if i == 0:
        return 0
    # The constant is only an initial guess; the two loops correct it exactly.
    k = int(i * 1.584962500721156) + 1
    p3 = power3(i)
    while (1 << k) >= p3:
        k -= 1
    while (1 << (k + 1)) < p3:
        k += 1
    return k


def sigma(n: int) -> int:
    """The coefficient stopping length for weight n+1 odd-position vectors."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n == 0:
        return 2
    return kappa(n + 1) + 1


def iter_admissible_positions(n: int) -> Iterator[tuple[tuple[int, ...], int]]:
    """Yield (positions,S) for A_n in rooted-tree generation order.

    S is the additive coefficient sum.  When a child appends position j,
    its sum is 3*S_parent + 2^j, so no vector is ever resimulated.
    """
    if n < 1:
        raise ValueError("n must be at least 1")

    # Root of A_1: positions (0,1), S=3*2^0+2^1=5.
    stack: list[tuple[tuple[int, ...], int, int]] = [((0, 1), 5, 1)]
    while stack:
        positions, additive_sum, weight_index = stack.pop()
        if weight_index == n:
            yield positions, additive_sum
            continue
        # positions represents A_weight_index.  To reach weight_index+1,
        # append j with last < j <= kappa(weight_index+1).
        upper = kappa(weight_index + 1)
        # Push in reverse so the pop order follows decreasing j, matching the
        # generation order described in the literature.
        for j in range(positions[-1] + 1, upper + 1):
            child = positions + (j,)
            child_sum = 3 * additive_sum + (1 << j)
            stack.append((child, child_sum, weight_index + 1))


@dataclass(frozen=True)
class ClassSolution:
    positions: tuple[int, ...]
    additive_sum: int
    x: int
    y: int
    difference: int  # y-x


@dataclass(frozen=True)
class LayerStats:
    n: int
    sigma: int
    modulus: int
    gap: int
    count: int
    descent_count: int
    fixed_count: int
    ascent_count: int
    max_s_over_modulus: float
    max_threshold_ratio: float
    max_normalized_defect: float
    min_normalized_margin: float
    worst_difference: int
    elapsed_seconds: float

    def as_json_dict(self) -> dict[str, object]:
        return {
            "n": self.n,
            "sigma": self.sigma,
            "modulus": str(self.modulus),
            "gap": str(self.gap),
            "count": self.count,
            "descent_count": self.descent_count,
            "fixed_count": self.fixed_count,
            "ascent_count": self.ascent_count,
            "max_s_over_modulus": self.max_s_over_modulus,
            "max_threshold_ratio": self.max_threshold_ratio,
            "max_normalized_defect": self.max_normalized_defect,
            "min_normalized_margin": self.min_normalized_margin,
            "worst_difference": str(self.worst_difference),
            "elapsed_seconds": self.elapsed_seconds,
        }


def solution_for_positions(
    n: int,
    positions: Sequence[int],
    additive_sum: int,
    inverse_power3: int,
) -> ClassSolution:
    """Compute the canonical solution x,y associated with admissible positions."""
    sig = sigma(n)
    modulus = 1 << sig
    power = power3(n + 1)
    x = (-inverse_power3 * additive_sum) % modulus
    if x == 0:
        x = modulus
    numerator = power * x + additive_sum
    if numerator % modulus:
        raise AssertionError("canonical representative does not satisfy divisibility")
    y = numerator // modulus
    return ClassSolution(
        positions=tuple(positions),
        additive_sum=additive_sum,
        x=x,
        y=y,
        difference=y - x,
    )


def analyze_layer(n: int) -> LayerStats:
    """Analyze every coefficient-stopping class in layer n."""
    if n < 1:
        raise ValueError("n must be at least 1")
    started = time.perf_counter()
    sig = sigma(n)
    modulus = 1 << sig
    power = power3(n + 1)
    gap = modulus - power
    inverse_power3 = pow(power % modulus, -1, modulus)

    count = descent_count = fixed_count = ascent_count = 0
    max_s_over_modulus = 0.0
    max_threshold_ratio = 0.0
    max_normalized_defect = float("-inf")
    min_normalized_margin = float("inf")
    worst_difference = 0

    for positions, additive_sum in iter_admissible_positions(n):
        sol = solution_for_positions(n, positions, additive_sum, inverse_power3)
        count += 1
        if sol.difference < 0:
            descent_count += 1
        elif sol.difference == 0:
            fixed_count += 1
        else:
            ascent_count += 1
            worst_difference = max(worst_difference, sol.difference)
        max_s_over_modulus = max(max_s_over_modulus, additive_sum / modulus)
        max_threshold_ratio = max(max_threshold_ratio, additive_sum / (gap * modulus))
        max_normalized_defect = max(max_normalized_defect, sol.difference / gap)
        min_normalized_margin = min(min_normalized_margin, -sol.difference / gap)

    return LayerStats(
        n=n,
        sigma=sig,
        modulus=modulus,
        gap=gap,
        count=count,
        descent_count=descent_count,
        fixed_count=fixed_count,
        ascent_count=ascent_count,
        max_s_over_modulus=max_s_over_modulus,
        max_threshold_ratio=max_threshold_ratio,
        max_normalized_defect=max_normalized_defect,
        min_normalized_margin=min_normalized_margin,
        worst_difference=worst_difference,
        elapsed_seconds=time.perf_counter() - started,
    )


def canonical_classes(n: int, limit: int | None = None) -> list[tuple[int, tuple[int, ...], int, int]]:
    """Return sample rows (x,positions,y,additive_sum) for a layer."""
    modulus = 1 << sigma(n)
    power = power3(n + 1)
    inverse_power3 = pow(power % modulus, -1, modulus)
    rows = []
    for index, (positions, additive_sum) in enumerate(iter_admissible_positions(n)):
        if limit is not None and index >= limit:
            break
        sol = solution_for_positions(n, positions, additive_sum, inverse_power3)
        rows.append((sol.x, positions, sol.y, additive_sum))
    return rows


def _cmd_layer(args: argparse.Namespace) -> int:
    stats = analyze_layer(args.n)
    text = json.dumps(stats.as_json_dict(), indent=2, sort_keys=True)
    if args.json:
        path = Path(args.json)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
        print(f"wrote {path}")
    else:
        print(text)
    return 0


def _cmd_classes(args: argparse.Namespace) -> int:
    rows = canonical_classes(args.n, args.limit)
    for x, positions, y, additive_sum in rows:
        pos = " ".join(map(str, positions))
        print(f"x={x} y={y} diff={y-x} positions=[{pos}] S={additive_sum}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    layer = subparsers.add_parser("layer", help="analyze one coefficient-stopping layer")
    layer.add_argument("n", type=int)
    layer.add_argument("--json", type=str)
    layer.set_defaults(func=_cmd_layer)

    classes = subparsers.add_parser("classes", help="print sample canonical classes")
    classes.add_argument("n", type=int)
    classes.add_argument("--limit", type=int, default=20)
    classes.set_defaults(func=_cmd_classes)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
