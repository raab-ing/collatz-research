#!/usr/bin/env python3
"""First retained shadow with no smaller visitor, for each initial odd run."""
import argparse
import json
from pathlib import Path


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=40959)
    parser.add_argument("--cap", type=int, default=2000)
    parser.add_argument("--certificate", type=Path,
                        default=Path("results/merger-depth-12.json"))
    args = parser.parse_args()
    data = json.loads(args.certificate.read_text())
    modulus = data["binary_modulus"]
    retained = set(data["binary_residues_without_these_prefix_mergers"])
    ternary = set(data["remaining_start_residues_mod9"])
    seen = {1, 2}  # Exhausts the entire future once either value is hit.
    first = {}
    for r in range(1, args.limit + 1):
        if r % 2 and r % 3 == 0 and r % modulus in retained and r % 9 in ternary:
            x = r
            k = 0
            while x % 2:
                x = step(x)
                k += 1
            if k >= 2 and x % 4 == 2:
                y = step(step(x))
                if y not in seen:
                    first.setdefault(k, {"initial_odds": k, "shadow": r,
                                         "clock": k + 2, "site": y})
        x = r
        path = []
        for _ in range(args.cap):
            if x in seen:
                break
            path.append(x)
            x = step(x)
        if x not in seen:
            raise SystemExit(f"no certified termination for {r} within cap {args.cap}")
        seen.update(path)
    print(json.dumps({"limit": args.limit, "cap": args.cap,
                      "fixtures": [first[k] for k in sorted(first)]}, indent=2))


if __name__ == "__main__":
    main()
