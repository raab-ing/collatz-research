#!/usr/bin/env python3
"""Resolve the depth-22 weight-eleven residuals one sparse high-bit layer at a time."""
import argparse
import hashlib
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from subprocess import check_output


def stopping_time(n, cap):
    x = n
    for j in range(1, cap + 1):
        x = (3*x + 1)//2 if x & 1 else x//2
        if x < n:
            return j
    raise RuntimeError(f"unresolved within {cap} shortcut steps: {n}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", default="results/weight-eleven-depth22.json")
    p.add_argument("--cap", type=int, default=2000)
    selection = p.add_mutually_exclusive_group()
    selection.add_argument("--only-high", type=int, choices=range(1, 9))
    selection.add_argument("--max-high", type=int, choices=range(1, 9))
    p.add_argument("--gmp", help="path to compiled weight_eleven_sparse_tail_gmp")
    p.add_argument("--jobs", type=int, default=1)
    p.add_argument("--all-low12", action="store_true",
                   help="instead cover all low-12 odd residues at weight twelve")
    p.add_argument("--low12-mask", help="use a residue receipt instead of all odd low-12 residues")
    p.add_argument("--first-high", type=int, choices=(12,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82,86,90,94))
    p.add_argument("--split-first", action="store_true",
                   help="evaluate the first-bit subtrees as separate GMP jobs")
    args = p.parse_args()
    if args.low12_mask and not args.all_low12:
        p.error("--low12-mask requires --all-low12")
    if args.split_first and not args.gmp:
        p.error("--split-first requires --gmp")
    first, weight = (12, 12) if args.all_low12 else (22, 11)
    first = args.first_high or first
    if args.low12_mask:
        inp = Path(args.low12_mask).read_bytes()
    elif args.all_low12:
        inp = json.dumps({"all": {"none": list(range(1, 4096, 2))}},
                         separators=(",", ":")).encode()
    else:
        inp = Path(args.input).read_bytes()
    parents = json.loads(inp)
    floor = 1 << 71
    out = {}
    for parent, row in sorted(parents.items()):
        out[parent] = {}
        high_counts = ((args.only_high,) if args.only_high else
                       range(1, (args.max_high or (5 if args.all_low12 else 3)) + 1))
        for missing in high_counts:
            stat = dict(prefixes=0, completed=0, below_floor=0, seeds=0,
                        bound=0, literal_max=0, literal_witness=None)
            out[parent][missing] = stat

            def visit(n, left, lo):
                j = stopping_time(n, args.cap)
                stat["bound"] = max(j, stat["bound"])
                if not left:
                    stat["completed"] += 1
                    if j > stat["literal_max"] or (
                        j == stat["literal_max"] and n < stat["literal_witness"]
                    ):
                        stat["literal_max"] = j
                        stat["literal_witness"] = n
                    return
                stat["prefixes"] += 1
                # Adding the next one at p >= j preserves strict descent by j.
                for bit in range(lo, j):
                    child = n + (1 << bit)
                    if left == 1 and child < floor:
                        stat["below_floor"] += 1
                    else:
                        visit(child, left - 1, bit + 1)

            seeds = sorted(y for y in row["none"] if y.bit_count() == weight - missing)
            stat["seeds"] = len(seeds)
            if args.gmp:
                tasks = [(y, missing, first) for y in seeds]
                if args.split_first:
                    tasks = []
                    for y in seeds:
                        j = stopping_time(y, args.cap)
                        stat["prefixes"] += 1
                        stat["bound"] = max(stat["bound"], j)
                        for bit in range(first, j):
                            child = y + (1 << bit)
                            if missing == 1 and child < floor:
                                stat["below_floor"] += 1
                            else:
                                tasks.append((child, missing - 1, bit + 1))
                    # Longer partial-start clocks tend to have larger subtrees.
                    tasks.sort(key=lambda z: stopping_time(z[0], args.cap) - z[2],
                               reverse=True)

                def gmp(task):
                    y, left, lo = task
                    result = list(map(int, check_output(
                        [args.gmp, str(y), str(left), str(args.cap), str(lo)]).split()))
                    if result[0] != y:
                        raise RuntimeError("accelerator echoed a different seed")
                    return result[1:]

                with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                    for counts in pool.map(gmp, tasks):
                        for key, count in zip(("prefixes", "completed", "below_floor"), counts[:3]):
                            stat[key] += count
                        bound, best, witness = counts[3:]
                        stat["bound"] = max(stat["bound"], bound)
                        if best and (best > stat["literal_max"] or (
                            best == stat["literal_max"] and witness < stat["literal_witness"]
                        )):
                            stat["literal_max"] = best
                            stat["literal_witness"] = witness
            else:
                for y in seeds:
                    visit(y, missing, first)

    result = dict(cap=args.cap, floor=floor, input_sha256=hashlib.sha256(inp).hexdigest(),
                  parents=out)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
