"""Targeted scan for anomalously divisible one-defect exponential sums.

Instead of scanning (U,q,V) blindly, scan small odd A,U,q directly and compute
N=v2(3^(U+1)A+2^(q-1)-1). Large N is exactly the exception mechanism that can
produce a small one-defect least realizer. This is a research scanner, not a
proof certificate.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path


def scan(max_a: int, max_u: int, max_q: int) -> dict:
    start = time.time()
    powers3 = [1]
    for _ in range(max_u + 1):
        powers3.append(powers3[-1] * 3)
    rows = []
    best = None
    loops = 0
    valid = 0
    for A in range(1, max_a, 2):
        for U in range(1, max_u + 1):
            product = powers3[U + 1] * A
            for q in range(2, max_q + 1):
                loops += 1
                L = product + (1 << (q - 1)) - 1
                N = (L & -L).bit_length() - 1
                if N < q + 1:
                    continue
                valid += 1
                m = (1 << (U + 1)) * A - 1
                ratio = math.log2(m) / (U + N)
                row = {
                    "ratio": ratio,
                    "U": U,
                    "q": q,
                    "V": N - q,
                    "m": m,
                    "A": A,
                    "valuation": N,
                    "sum_bit_length": L.bit_length(),
                }
                if ratio < 0.65:
                    rows.append(row)
                if best is None or ratio < best["ratio"]:
                    best = row
    rows.sort(key=lambda z: z["ratio"])
    return {
        "parameters": {"max_A_exclusive": max_a, "max_U": max_u, "max_q": max_q},
        "loops": loops,
        "valid_valuation_events": valid,
        "seconds": time.time() - start,
        "best": best,
        "rows_below_0.65": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-a", type=int, default=20000)
    parser.add_argument("--max-u", type=int, default=240)
    parser.add_argument("--max-q", type=int, default=36)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = scan(args.max_a, args.max_u, args.max_q)
    text = json.dumps(result, indent=2)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("loops", "valid_valuation_events", "seconds", "best")}, indent=2))


if __name__ == "__main__":
    main()
