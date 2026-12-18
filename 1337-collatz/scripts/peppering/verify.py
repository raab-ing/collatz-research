#!/usr/bin/env python3
import argparse
from array import array
from collections import Counter
import csv
from functools import cache
import gzip
import json
from pathlib import Path


WIDTH = 12
csv.field_size_limit(10_000_000)


def step(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def make_table():
    table = []
    for n in range(1 << WIDTH):
        odds = 0
        for _ in range(WIDTH):
            odds += n & 1
            n = step(n)
        table.append((odds, 3 ** odds, n))
    return table


TABLE = make_table()


def read_hex(path):
    return int(path.read_text(), 16)


def rows(path):
    use_open = gzip.open if path.suffix == ".gz" else open
    with use_open(path, "rt", newline="") as source:
        yield from csv.DictReader(source, delimiter="\t")


def ordinary(n):
    cap = 16 * n.bit_length() + 1000000
    for first_one in range(cap):
        if n == 1:
            return first_one
        if n & 1:
            n = 3 * n + 1
        else:
            n //= 2
    raise RuntimeError("small ordinary reference hit its cap")


def real_key(n, depth):
    odds = 0
    for _ in range(depth):
        if n & 1:
            n = 3 * n + 1
            odds += 1
        n //= 2
    return odds, n


def first_merge(residue, left, right, upper):
    a, b = residue + left, residue + right
    odds_a = odds_b = 0
    for j in range(1, upper + 1):
        odds_a += a & 1
        odds_b += b & 1
        a, b = step(a), step(b)
        if odds_a == odds_b and a == b:
            return j
    raise RuntimeError("no merger at the recorded upper bound")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("residue", type=Path)
    parser.add_argument("leaders", type=Path)
    parser.add_argument("mapping", type=Path)
    parser.add_argument("--ordinary-base", type=Path)
    parser.add_argument("--latest-merger", action="store_true")
    args = parser.parse_args()
    formal = read_hex(args.residue)
    groups = {int(row["offset"]): row for row in rows(args.leaders)}
    depth, = {int(row["stage"]) for row in groups.values()}
    assert 0 <= formal < 1 << depth

    @cache
    def residue(j):
        return formal % (1 << j)

    def key(offset, j):
        n = residue(j) + offset
        odds = 0
        full, tail = divmod(j, WIDTH)
        for _ in range(full):
            odd_count, scale, low = TABLE[n & ((1 << WIDTH) - 1)]
            odds += odd_count
            n = (n >> WIDTH) * scale + low
        for _ in range(tail):
            odds += n & 1
            n = step(n)
        return odds, n

    parent_key = cache(key)
    actual_base = read_hex(args.ordinary_base) if args.ordinary_base else None
    if actual_base is not None:
        assert actual_base >= 2 << depth and actual_base % (1 << depth) == formal

    leaders = array("I")
    merge_stages = array("I")
    weight = Counter()
    actual_keys = {}
    actual_delays = {}
    latest_stage = 0
    latest_edges = []
    for offset, row in enumerate(rows(args.mapping)):
        assert offset == int(row["offset"])
        parent, stage, leader = (int(row[field]) for field in ("parent", "merge_stage", "leader"))
        if parent == offset:
            assert not stage and leader == offset and leader in groups
        else:
            assert parent < offset and 0 < stage <= depth
            assert not merge_stages[parent] or stage < merge_stages[parent]
            assert leader == leaders[parent]
            assert key(offset, stage) == parent_key(parent, stage)
            if stage > latest_stage:
                latest_stage, latest_edges = stage, [(offset, parent)]
            elif stage == latest_stage:
                latest_edges.append((offset, parent))
        merge_stages.append(stage)
        leaders.append(leader)
        weight[leader] += 1

        if actual_base is not None:
            literal = real_key(actual_base + offset, depth)
            assert (literal[0], literal[1] - (actual_base >> depth) * 3 ** literal[0]) == key(offset, depth)
            assert actual_keys.setdefault(literal, leader) == leader
            delay = ordinary(actual_base + offset)
            assert actual_delays.setdefault(leader, delay) == delay

    expected_weights = {leader: int(row["multiplicity"]) for leader, row in groups.items()}
    assert weight == expected_weights
    final_keys = set()
    for leader, row in groups.items():
        expected = int(row["odd_count"]), int(row["low_hex"], 16)
        assert key(leader, depth) == expected
        assert expected not in final_keys
        final_keys.add(expected)

    summary = dict(offsets=len(leaders), membership_edges=len(leaders) - len(groups),
                   groups=len(groups), ordinary_traces=len(leaders) if actual_base is not None else 0)
    if args.latest_merger:
        last = max(first_merge(residue(latest_stage), left, right, latest_stage)
                   for left, right in latest_edges)
        summary.update(last_merge_stage=latest_stage, last_exact_merge=last)
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
