#!/usr/bin/env python3
"""Replay the exact projected savings with empty middle intervals."""
from fractions import Fraction
import json

L = 617121040
P = (24320, 24448, 24576, 24704, 24832, 24960, 25088, 25216, 25344)
D = 225708125940


def compare(width, J, v):
    a = (width - J - 59)//2
    j0 = (2*(v+1)*J+v)//(2*(2*a+J))+1
    j1 = min(v, ((4*v+2)*J+v)//(4*(a+J)))
    cnt = max(0, j1-j0+1)
    direct = sum(max(0, min(2*a*j, 2*J*(v-j),
                              2*(2*a+J)*j-2*(v+1)*J-v))
                 for j in range(1, v+1))
    closed = ((2*a+J)*cnt*(j0+j1)-2*cnt*(v+1)*J-cnt*v
              + J*(v-j1-1)*(v-j1))
    if closed != direct:
        raise ArithmeticError((width, J, v, closed, direct))
    return a, j0, j1, str(Fraction(closed, 2))


def main():
    result = []
    for width in (L, L-64):
        for p in P:
            J = (L-60)*p//25600
            first = (D//5)//J
            last = (D+(1<<38)-1)//J
            empty, witness = 0, None
            for v in range(first, last+1):
                a, j0, j1, saving = compare(width, J, v)
                if j0 > j1:
                    empty += 1
                    if witness is None:
                        witness = dict(v=v, a=a, j0=j0, j1=j1, saving=saving)
            result.append(dict(width=width, numerator=p, J=J, first=first,
                               last=last, empty_intervals=empty, witness=witness))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
