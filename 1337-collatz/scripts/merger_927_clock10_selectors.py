#!/usr/bin/env python3
"""Exact clock-ten ternary selectors with at most ten inverse doublings."""
import json


def main():
    old_stride = 1024*729
    stride = 1024*3**12
    target_stride = 3**19
    hits, expansive_base_hits, eventual_only = [], [], []
    visits = 0
    for i in range(729):
        n = 927+old_stride*i
        y = 1982+3**13*i
        queue = [(y, target_stride, 0, 0, "")]
        choices = []
        while queue:
            x, d, e, q, word = queue.pop()
            visits += 1
            if x < n and d > stride:
                expansive_base_hits.append([i, word, x, d])
            if d < stride or (d == stride and x < n):
                if x >= n:
                    eventual_only.append([i, word, x, d])
                choices.append((e, q, word, x, d))
                continue
            if e < 10:
                queue.append((2*x, 2*d, e+1, q, word+"E"))
            if q < 19 and x % 3 == 2:
                queue.append(((2*x-1)//3, 2*d//3, e, q+1, word+"O"))
        if choices:
            e, q, word, x, d = min(choices)
            hits.append({"index": i, "ternary": n % 3**12, "original": n,
                         "source": x, "source_stride": d, "even": e, "odd": q,
                         "reverse_word": word})
    print(json.dumps({"original_clock": 10, "incoming_even_cap": 10,
                      "resume_odd_cap": 19, "ternary_classes": 729,
                      "nodes": visits, "selectors": hits,
                      "expansive_base_hits": expansive_base_hits,
                      "eventual_only": eventual_only}, indent=2))


if __name__ == "__main__":
    main()
