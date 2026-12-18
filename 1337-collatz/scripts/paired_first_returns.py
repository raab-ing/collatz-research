"""Exact finite survey of first balanced returns of (x, 9x-1)."""

import json
from fractions import Fraction

MAX_CLOCK = 9


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def first_returns():
    rows = []
    for h in range(1, MAX_CLOCK+1):
        for r in range(1, 2**h+1):
            x, y = r, 9*r-1
            px = py = 0
            for j in range(1, h+1):
                px += x % 2
                py += y % 2
                x, y = T(x), T(y)
                if px == py and y == 9*x-1:
                    if j == h:
                        rows.append(dict(h=h, r=r, p=px, parent=x,
                                         offset=2**h*x-3**px*r))
                    break
    return rows


def exact_max(rows, H, generations):
    eligible = [z for z in rows if z["h"] <= H]
    period = 3**(generations * max((z["p"] for z in eligible), default=0))
    best, arg = Fraction(0), 1

    def endpoints(x, depth):
        if depth == 0:
            yield x
            return
        for z in eligible:
            m = 3**z["p"]
            v, rem = divmod(x-z["parent"], m)
            if rem:
                continue
            if v < 0:
                raise ValueError("parent is not the least positive representative")
            yield from endpoints(z["r"]+2**z["h"]*v, depth-1)

    for a in range(1, period+1):
        mass = sum((Fraction(a, y) for y in endpoints(a, generations)), Fraction(0))
        if mass > best:
            best, arg = mass, a
    return dict(H=H, generations=generations, period=period, arg=arg,
                max_ratio=f"{best.numerator}/{best.denominator}")


if __name__ == "__main__":
    rows = first_returns()
    maxima = [exact_max(rows, h, 1) for h in range(1, MAX_CLOCK+1)]
    maxima.extend(exact_max(rows, h, 2) for h in (8, 9))
    print(json.dumps(dict(max_clock=MAX_CLOCK, rows=rows, maxima=maxima), indent=2))
