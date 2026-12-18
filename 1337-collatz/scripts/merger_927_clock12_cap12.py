#!/usr/bin/env python3
"""Exact two-clock-later selector for the protected 927 parent."""
import json


def inverse_census(n, start, delta, stride, even, odd, prefix="", cap=10):
    queue = [(start, delta, even, 0, prefix)]
    hits, exceptions = [], []
    nodes = 0
    while queue:
        x, d, e, q, word = queue.pop()
        nodes += 1
        if (x < n and d > stride) or (x >= n and d < stride):
            exceptions.append([x, d, word])
        if d < stride or (d == stride and x < n):
            hits.append((e, q, word, x, d))
            continue
        if e < cap:
            queue.append((2*x, 2*d, e+1, q, word+"E"))
        if q < odd and x % 3 == 2:
            queue.append(((2*x-1)//3, 2*d//3, e, q+1, word+"O"))
    return min(hits) if hits else None, nodes, exceptions


def main():
    precision = 14
    stride = 4096*3**precision
    hits, exceptions = [], []
    nodes = 0
    for i in range(3**(precision-6)):
        n = 927+4096*729*i
        x = 1982+4*3**13*i
        a12, count, errs = inverse_census(n, 3*(x+1)-1, 4*3**(precision+8),
                                        stride, 2, precision+8, "EE", 12)
        nodes += count
        exceptions.extend([i, *err] for err in errs)
        if a12:
            a10, _, _ = inverse_census(n, x, 4*3**(precision+7), stride, 0, precision+7, cap=11)
            hits.append([i,n%3**precision,n,a12,a10])
    print(json.dumps({"nodes":nodes,"hits":hits,"exceptions":exceptions}, indent=2))


if __name__ == "__main__":
    main()
