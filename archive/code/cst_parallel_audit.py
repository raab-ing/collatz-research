"""Parallel structural audits for inverse freezing and terminal wrap exclusion."""

from __future__ import annotations

import argparse
import json
import sys
import math
import multiprocessing as mp
import time
from fractions import Fraction
from pathlib import Path

sys.set_int_max_str_digits(0)

from cst import power3, sigma
from cst_inverse_freeze import inverse_bootstrap
from cst_small_seed_verify import zero_defect_correction


def vp(x: int, p: int) -> int:
    c = 0
    while x % p == 0:
        x //= p
        c += 1
    return c


def audit_layer(n: int) -> dict:
    """Compact exact structural data for one layer."""
    d = n + 1
    k = sigma(n)
    D = (1 << k) - power3(d)
    q0 = zero_defect_correction(n)
    roof = Fraction(q0, D)
    boot = inverse_bootstrap(n)
    margin_max = q0 >> k
    if margin_max < 1:
        max_v2 = max_v3 = 0
    else:
        max_v2 = max(vp(g, 2) for g in range(1, margin_max + 1))
        max_v3 = max(vp(g, 3) for g in range(1, margin_max + 1))
    terminal = boot["terminal_integer_strictly_below_ceiling"]
    activation_ok = 2 * power3(k) * (terminal + 1) <= (1 << (2 * k))
    return {
        "n": n,
        "d": d,
        "k": k,
        "roof_float": float(roof),
        "log2_roof": math.log2(float(roof)) if roof else 0.0,
        "zero_run_exclusion_roof_ok": roof < (1 << (d - 1)),
        "initial_tail_radius": boot["initial_tail_radius"],
        "quantization_condition": boot["quantization_condition"],
        "terminal_inverse_seed_bound": terminal,
        "activation_bound_ok": activation_ok,
        "margin_max": margin_max,
        "margin_max_v2": max_v2,
        "margin_max_v3": max_v3,
    }


def worker(args):
    start, stop = args
    return [audit_layer(n) for n in range(start, stop)]


def split_ranges(start: int, stop: int, parts: int):
    total = stop - start
    step = max(1, math.ceil(total / parts))
    return [(a, min(stop, a + step)) for a in range(start, stop, step)]


def run_audit(start: int, stop: int, processes: int, output: str) -> dict:
    t0 = time.time()
    ranges = split_ranges(start, stop, processes)
    rows = []
    with mp.Pool(processes) as pool:
        for part in pool.imap_unordered(worker, ranges):
            rows.extend(part)
    rows.sort(key=lambda r: r["n"])
    summary = {
        "start": start,
        "stop_exclusive": stop,
        "processes": processes,
        "elapsed_seconds": time.time() - t0,
        "layer_count": len(rows),
        "quantization_failures": [r["n"] for r in rows if not r["quantization_condition"]],
        "zero_run_exclusion_failures": [r["n"] for r in rows if not r["zero_run_exclusion_roof_ok"]],
        "activation_bound_failures": [r["n"] for r in rows if not r["activation_bound_ok"]],
        "max_terminal_inverse_seed_bound": max(r["terminal_inverse_seed_bound"] for r in rows),
        "max_initial_tail_radius": max(r["initial_tail_radius"] for r in rows),
        "max_margin_max": max(r["margin_max"] for r in rows),
        "max_margin_v2": max(r["margin_max_v2"] for r in rows),
        "max_margin_v3": max(r["margin_max_v3"] for r in rows),
        "rows": rows,
    }
    Path(output).write_text(json.dumps(summary))
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=3)
    parser.add_argument("--stop", type=int, default=10001)
    parser.add_argument("--processes", type=int, default=min(48, mp.cpu_count()))
    parser.add_argument("--output", default="data/cst-parallel-structural-audit.json")
    args = parser.parse_args()
    summary = run_audit(args.start, args.stop, args.processes, args.output)
    lite = {k: v for k, v in summary.items() if k != "rows"}
    print(json.dumps(lite, indent=2))


if __name__ == "__main__":
    main()
