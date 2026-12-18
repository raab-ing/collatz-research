#!/usr/bin/env python3
"""Exact later-site inverse budgets on the 927 parent."""
import argparse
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--clocks17-18', action='store_true')
    late = parser.parse_args().clocks17_18
    least, last = (17, 18) if late else (13, 16)
    children = [12, 16, 24, 26, 28, 32, 42, 44, 48, 56, 58] if late else range(16)
    dyadic_stride = 2**last
    # Only the old clock-10 misses.
    old = {233478, 269199, 308565, 420102, 520704}
    rows = []
    stride = dyadic_stride*3**12
    for j in children:
        nodes, direct = 0, 0
        hits = []
        r = 927+4096*j
        r += dyadic_stride*((198-r)*pow(dyadic_stride, -1, 729)%729)
        for i in range(729):
            n = r+dyadic_stride*729*i
            if n % 3**12 in old or n % 3**11 == 13320:
                continue
            y, d, p = n, stride, 0
            for a in range(1, last+1):
                if y % 2:
                    y, d, p = (3*y+1)//2, 3*d//2, p+1
                else:
                    y, d = y//2, d//2
                if (y < n) != (d < stride):
                    raise ArithmeticError((a, n, y, d))
                if y < n:
                    direct += 1
                    break
                if a < least:
                    continue
                if a-p < 4:
                    raise ArithmeticError((a,p))
                w, nn, errs = inverse_census(n, y, d, stride, 0, p+12, cap=11)
                nodes += nn
                if errs:
                    raise ArithmeticError((a, n, errs))
                if w:
                    hits.append([i, a, n, *w])
                    break
        rows.append({"binary_child":j,"direct_descent":direct,
                     "searched_nodes":nodes,"smaller_merger":hits})
    print(json.dumps({"max_clock":last,"incoming_even_cap":11,
                      "ternary_precision":12,"rows":rows}, indent=2))


if __name__ == "__main__":
    main()
