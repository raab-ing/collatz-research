"""Replay selected arithmetic against a pinned checkout of Santiago Armstrong's notebook."""
import argparse
from collections import Counter, defaultdict
import csv
from io import StringIO
import json
from math import gcd
from pathlib import Path
import subprocess

MAIN = "d99505da4bc51849169cce0a7a46f0fce302afd0"


def source(checkout, path):
    return subprocess.check_output(["git", "-C", str(checkout), "show", f"{MAIN}:{path}"], text=True)


def odd_step(n, d=1):
    y = 3 * n + d
    return y // (y & -y)


def cycle_corpus(checkout):
    path = "areas/cycles/results/actual-cycles-3x-d-corpus/actual_cycles.json"
    cycles = json.loads(source(checkout, path))["cycles"]
    known = defaultdict(dict)
    primitive = set()
    for row in cycles:
        d, states, word = row["d"], row["states"], row["word"]
        assert len(states) == len(word) == row["m"]
        assert states[0] == min(states) == row["minimum"]
        intercept, power = 0, 1
        for n, successor, v in zip(states, states[1:] + states[:1], word):
            assert n > 0 and n % 2 and v > 0
            assert 3 * n + d == successor << v
            assert n not in known[d]
            known[d][n] = states[0]
            intercept = 3 * intercept + power
            power <<= v
        denominator = power - 3 ** len(word)
        factor = gcd(denominator, intercept)
        assert (intercept, denominator, factor) == (row["C"], row["D"], row["gcd_C_D"])
        assert states[0] * denominator == d * intercept
        assert row["reduced_denominator"] == denominator // factor
        primitive.add((denominator // factor, intercept // factor))

    assert set(known) == {d for d in range(1, 1000) if gcd(d, 6) == 1}
    assert known[1] == {1: 1}
    count = 0
    for d, basin in known.items():
        catalogue = set(basin.values())
        reached = set()
        for seed in range(1, 5001, 2):
            n, trail = seed, []
            while n not in basin:
                if len(trail) >= 10000:
                    raise RuntimeError(f"Orbit unresolved for d={d}, seed={seed}")
                trail.append(n)
                n = odd_step(n, d)
            minimum = basin[n]
            reached.add(minimum)
            basin.update(dict.fromkeys(trail, minimum))
            count += 1
        assert reached == catalogue
    return {"seeds": count, "parameters": len(known), "cycles": len(cycles),
            "primitive_cycles": len(primitive)}


def finite_current(checkout):
    path = "areas/convergence/results/actual-graph-current-compiler/forced_U112_current.csv"
    rows = list(csv.DictReader(StringIO(source(checkout, path))))
    div = Counter()
    for row in rows:
        n, w = int(row["state"]), int(row["weight"])
        assert n > 1 and n % 2 and w > 0
        div[n] += w
        target = odd_step(n)
        if target != 1:
            div[target] -= w
    assert {n: w for n, w in div.items() if w} == dict.fromkeys(range(3, 112, 2), 1)
    return {"rows": len(rows), "unit_sources": sum(div.values())}


def near_critical_word():
    word = (1, 1, 3, 1, 2, 1, 1, 1, 1, 2, 1, 5)
    length, total = len(word), sum(word)
    intercept = sum(3 ** (length - 1 - j) * 2 ** sum(word[:j]) for j in range(length))
    denominator = 2 ** total - 3 ** length
    factor = gcd(intercept, denominator)
    assert 3 ** length < 2 ** total < 2 * 3 ** length
    assert (intercept, denominator, factor) == (1291961, 517135, 1753)
    order = gcd(total, length)
    assert order == 4
    a, b = 2 ** (total // order), 3 ** (length // order)
    assert (a - b) * (a + b) * (a * a + b * b) == denominator
    assert a * a + b * b == factor and factor ** 2 > 2 ** total
    distances = {s: sum(x != y for x, y in zip(word, word[s:] + word[:s])) for s in range(1, length)}
    assert min(distances.values()) == 4
    assert [s for s, d in distances.items() if d == 4] == [5, 7]
    start, addend = intercept // factor, denominator // factor
    assert (start, addend) == (737, 295)
    n = start
    states = []
    for exponent in word:
        states.append(n)
        numerator = 3 * n + addend
        assert (numerator & -numerator) == (1 << exponent)
        n = numerator >> exponent
    assert n == start and min(states) == start and len(set(states)) == length
    return {"minimum": start, "addend": addend, "gcd": factor, "minimum_rotation_distance": 4}


def inverse_coding():
    residues = (1, 2, 4, 5, 7, 8)
    tables = [dict(zip(residues, values)) for values in ((4, 3, 6, 3, 4, 5), (8, 7, 8, 9, 10, 7))]
    for table, (low, high) in zip(tables, ((3, 6), (7, 10))):
        for residue, exponent in table.items():
            assert low <= exponent <= high
            assert ((residue << exponent) % 9) in (4, 7)
    level, seen = [1], {1}
    for depth in range(1, 15):
        children = []
        for parent in level:
            for bit in (0, 1):
                exponent = tables[bit][parent % 9]
                numerator = (parent << exponent) - 1
                child, remainder = divmod(numerator, 3)
                assert remainder == 0 and child % 2 and child % 3
                assert odd_step(child) == parent and child > 2 * parent
                assert child not in seen
                seen.add(child)
                children.append(child)
        level = children
        assert len(level) == 2 ** depth
    return {"words_including_empty": len(seen), "maximum_word_length": 14}


def two_late_arms():
    def trace(n):
        path = [n]
        while path[-1] != 2:
            n = path[-1]
            path.append(n // 2 if n % 2 == 0 else (3 * n + 1) // 2)
            if len(path) > 1000:
                raise RuntimeError("Exceeded finite replay horizon")
        return path

    out = {}
    for n in (72073382, 108110074, 108110075, 121623835):
        a, b = trace(n), trace(n + 1)
        assert set(a[:313]).isdisjoint(b[:313])
        right = set(b)
        first = next(x for x in a if x in right)
        assert first == 29
        out[n] = [a.index(first), b.index(first)]
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with ordinary Python so the arithmetic checks are enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="local stgoa/collatz Git checkout containing the pinned commit")
    args = parser.parse_args()
    results = {
        "cycle_corpus": cycle_corpus(args.checkout),
        "finite_current": finite_current(args.checkout),
        "near_critical_word": near_critical_word(),
        "inverse_coding": inverse_coding(),
        "two_late_arms": two_late_arms(),
    }
    print(json.dumps(results, indent=2))
