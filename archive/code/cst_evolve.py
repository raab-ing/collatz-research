"""Genetic-programming experiments for Collatz stopping-time structure.

This is hypothesis-discovery infrastructure, not a proof engine.  Expressions
are scored on disjoint train/test seeds and complexity-penalized to reduce
overfitting.
"""

from __future__ import annotations

import json
import math
import operator
import random
import time
from pathlib import Path

import numpy as np

from cst_cellular import alternating_suffix_length, valuation2
from cst_stopping import accelerated


def stopping_time(x: int, cap: int = 10000) -> int:
    """First accelerated iterate strictly below x, capped for safety."""
    value = int(x)
    for steps in range(1, cap + 1):
        value = accelerated(value)
        if value < x:
            return steps
    raise ValueError(f"stopping time cap exceeded for {x}")


def trailing_ones(x: int) -> int:
    count = 0
    while x & 1:
        count += 1
        x >>= 1
    return count


def bit_entropy(x: int) -> float:
    length = x.bit_length()
    ones = x.bit_count()
    if ones in (0, length):
        return 0.0
    p = ones / length
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def make_dataset(lo: int, hi: int) -> dict[str, np.ndarray]:
    """Odd-seed feature matrix and log stopping-time target."""
    seeds = np.arange(lo | 1, hi + 1, 2, dtype=np.int64)
    tau = np.array([stopping_time(int(x)) for x in seeds], dtype=float)
    data = {
        "seed": seeds,
        "tau": tau,
        "target": np.log1p(tau),
        "one": np.ones(len(seeds)),
        "logn": np.log(seeds.astype(float)),
        "bitlen": np.array([int(x).bit_length() for x in seeds], dtype=float),
        "popcount": np.array([int(x).bit_count() for x in seeds], dtype=float),
        "v2": np.array([valuation2(int(x)) for x in seeds], dtype=float),
        "trailingones": np.array([trailing_ones(int(x)) for x in seeds], dtype=float),
        "altsuffix": np.array([alternating_suffix_length(int(x)) for x in seeds], dtype=float),
        "bitentropy": np.array([bit_entropy(int(x)) for x in seeds], dtype=float),
        "mod3": (seeds % 3).astype(float),
        "mod5": (seeds % 5).astype(float),
        "mod8": (seeds % 8).astype(float),
        "mod16": (seeds % 16).astype(float),
    }
    data["density"] = data["popcount"] / data["bitlen"]
    return data


FEATURES = (
    "one", "logn", "bitlen", "popcount", "v2", "trailingones", "altsuffix",
    "bitentropy", "density", "mod3", "mod5", "mod8", "mod16",
)
CONSTANTS = (0.5, 1.0, 2.0, 3.0, 1.585, 0.631)
BINOPS = ("add", "sub", "mul", "div", "max", "min")
UNOPS = ("neg", "abs", "log1p", "sqrt")


def random_expr(rng: random.Random, depth: int):
    if depth <= 0 or rng.random() < 0.32:
        if rng.random() < 0.78:
            return ("var", rng.choice(FEATURES))
        return ("const", rng.choice(CONSTANTS))
    if rng.random() < 0.82:
        return (rng.choice(BINOPS), random_expr(rng, depth - 1), random_expr(rng, depth - 1))
    return (rng.choice(UNOPS), random_expr(rng, depth - 1))


def node_count(expr) -> int:
    if expr[0] in ("var", "const"):
        return 1
    return 1 + sum(node_count(part) for part in expr[1:])


def evaluate(expr, data: dict[str, np.ndarray]) -> np.ndarray:
    op = expr[0]
    if op == "var":
        return data[expr[1]]
    if op == "const":
        return np.full_like(data["target"], expr[1], dtype=float)
    if op in BINOPS:
        a = evaluate(expr[1], data)
        b = evaluate(expr[2], data)
        with np.errstate(all="ignore"):
            if op == "add": out = a + b
            elif op == "sub": out = a - b
            elif op == "mul": out = a * b
            elif op == "div": out = a / np.where(np.abs(b) < 1e-9, np.sign(b) * 1e-9 + (b == 0), b)
            elif op == "max": out = np.maximum(a, b)
            elif op == "min": out = np.minimum(a, b)
        return np.nan_to_num(out, nan=0.0, posinf=1e6, neginf=-1e6)
    a = evaluate(expr[1], data)
    with np.errstate(all="ignore"):
        if op == "neg": out = -a
        elif op == "abs": out = np.abs(a)
        elif op == "log1p": out = np.log1p(np.abs(a))
        elif op == "sqrt": out = np.sqrt(np.abs(a))
    return np.nan_to_num(out, nan=0.0, posinf=1e6, neginf=-1e6)


def pearson(a: np.ndarray, b: np.ndarray) -> float:
    if float(np.std(a)) < 1e-12 or float(np.std(b)) < 1e-12:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def metrics(expr, data: dict[str, np.ndarray]) -> dict:
    pred = evaluate(expr, data)
    err = pred - data["target"]
    return {
        "mae": float(np.mean(np.abs(err))),
        "rmse": float(np.sqrt(np.mean(err * err))),
        "corr": pearson(pred, data["target"]),
        "nodes": node_count(expr),
    }


def expr_string(expr) -> str:
    op = expr[0]
    if op == "var": return expr[1]
    if op == "const": return str(expr[1])
    if op in BINOPS:
        symbols = {"add": "+", "sub": "-", "mul": "*", "div": "/", "max": "max", "min": "min"}
        if op in ("max", "min"):
            return f"{op}({expr_string(expr[1])},{expr_string(expr[2])})"
        return f"({expr_string(expr[1])}{symbols[op]}{expr_string(expr[2])})"
    return f"{op}({expr_string(expr[1])})"


def crossover(rng: random.Random, a, b):
    """One-point subtree crossover."""
    a = list(a) if not isinstance(a, tuple) else a
    # Simpler robust variant: replace one random subtree in a copy with b at shallow depth.
    def clone(x):
        return tuple(clone(y) for y in x) if isinstance(x, tuple) else x
    donor = clone(b)
    offspring = clone(a)
    if rng.random() < 0.5 or offspring[0] in ("var", "const"):
        return donor if rng.random() < 0.3 else offspring
    # Replace a randomly selected direct child when compound.
    if len(offspring) >= 2:
        idx = rng.randrange(1, len(offspring))
        parts = list(offspring)
        parts[idx] = donor if rng.random() < 0.35 else parts[idx]
        return tuple(parts)
    return offspring


def mutate(rng: random.Random, expr, max_depth: int = 3):
    if rng.random() < 0.18 or expr[0] in ("var", "const"):
        return random_expr(rng, max_depth)
    parts = list(expr)
    idx = rng.randrange(1, len(parts))
    parts[idx] = mutate(rng, parts[idx], max_depth)
    return tuple(parts)


def evolve(train, test, seed: int = 0, population_size: int = 160, generations: int = 80) -> dict:
    rng = random.Random(seed)
    population = [random_expr(rng, 3) for _ in range(population_size)]

    def fitness(expr):
        m = metrics(expr, train)
        return m["mae"] - 0.10 * max(0.0, m["corr"]) + 0.004 * m["nodes"]

    started = time.perf_counter()
    best = None
    for generation in range(generations):
        scored = sorted((fitness(expr), expr) for expr in population)
        if best is None or scored[0][0] < best[0]:
            best = scored[0]
        elite = [expr for _fit, expr in scored[:16]]
        population = elite[:]
        while len(population) < population_size:
            parent = elite[rng.randrange(len(elite))]
            if rng.random() < 0.55:
                child = mutate(rng, parent)
            else:
                child = crossover(rng, parent, elite[rng.randrange(len(elite))])
            if node_count(child) <= 34:
                population.append(child)
    expr = best[1]
    return {
        "seed": seed,
        "expression": expr_string(expr),
        "train": metrics(expr, train),
        "test": metrics(expr, test),
        "fitness": best[0],
        "seconds": time.perf_counter() - started,
    }


def run_experiment(path: str | Path = "data/cst-evolution-stopping-time.json") -> dict:
    odd = make_dataset(3, 1501)
    rng = np.random.default_rng(123)
    indices = np.arange(len(odd["seed"]))
    rng.shuffle(indices)
    cut = len(indices) // 2
    def subset(ix):
        return {key: (value[ix] if isinstance(value, np.ndarray) else value) for key, value in odd.items()}
    train, test = subset(indices[:cut]), subset(indices[cut:])
    rows = [evolve(train, test, seed=s) for s in range(5)]
    rows.sort(key=lambda r: (r["test"]["mae"] - 0.1 * r["test"]["corr"] + 0.004 * r["test"]["nodes"]))
    out = {
        "description": "complexity-penalized genetic programs predicting log1p accelerated stopping time from odd-seed bitwise features",
        "train_test_split": "random disjoint odd seeds 3..1501",
        "rows": rows,
    }
    Path(path).write_text(json.dumps(out, indent=2), encoding="utf-8")
    return out


if __name__ == "__main__":
    result = run_experiment()
    for row in result["rows"]:
        print(row["expression"], row["train"], row["test"])
