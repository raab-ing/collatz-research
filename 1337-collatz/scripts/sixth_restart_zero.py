#!/usr/bin/env python3
"""Enumerate sixth-fall zero clearances via reflected forward powers."""
import argparse
import json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-power", type=int, default=500)
    args = parser.parse_args()
    if args.max_power < 0:
        parser.error("max-power must be nonnegative")
    layer = [(21, "G")]
    for r in range(5, 0, -1):
        nxt = []
        for a, word in layer:
            nxt.append((a - 2 ** (r - 1), word + "F"))
            if a % 3 == 0:
                nxt.append((a // 3, word + "G"))
        layer = nxt
    seeds = [(-a, word) for a, word in layer if word.startswith("GF")]
    by_value = {}
    for value, head in seeds:
        by_value.setdefault(value, []).append(head)

    hits = []
    steps = 0
    for k in range(args.max_power + 1):
        d = 3**k
        evens = odds = 0
        route = []
        while d > 0 and evens <= k + 7:
            for head in by_value.get(d, ()):
                s = k + odds + head.count("G")
                if s >= 3 and evens + head.count("F") == k + 7:
                    hits.append({"power": k, "restart_odds": s,
                                 "reflection_steps": evens + odds,
                                 "word": head + "".join(reversed(route))})
            if d % 2 == 1:
                d = (d - 1) // 2
                evens += 1
                route.append("F")
            else:
                d = 3 * d // 2
                odds += 1
                route.append("G")
            steps += 1
    print(json.dumps({"max_power": args.max_power, "reflection_steps": steps,
                      "seeds": [{"magnitude": d, "head": w} for d, w in seeds],
                      "zero_words": hits}, indent=2))


if __name__ == "__main__":
    main()
