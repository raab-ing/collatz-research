#!/usr/bin/env python3
"""Replay one explicit bounded-visitor construction with a prescribed suffix."""
import json
import sys


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def run(E, r, tail, mode=''):
    M = len(tail)
    if not (1 <= E <= 10 and 2 <= r <= 8 and 1 <= M <= 80):
        raise ValueError("direct replay bounds: 1<=E<=10, 2<=r<=8, 1<=len(tail)<=80")
    if set(tail) - set("EO"):
        raise ValueError("tail must use only E and O")
    K, J, B = 6*E+6*M+7, 2*M, 4*E
    if mode == "equal":
        if r < 3:
            raise ValueError("equal-rise replay needs at least three long rises")
        K, J = max(6*E+4, 3*E+M+1, 2*M+4), 0
        word = ("O"*K+"E")*r+tail
    elif mode == "staggered":
        if r < 3:
            raise ValueError("staggered replay needs at least three long rises")
        K, J = 6*E+3*M+7, 0
        before = K+6*E+2*(M+1)+4
        word = ("O"*before+"E")*(r-1)+"O"*K+"E"+tail
    else:
        word = ("O"*K+"E")*r+"O"*J+tail
    n, x, stride, modulus = 0, 0, 1, 1
    for c in word:
        if x % 2 != (c == "O"):
            n, x = n+modulus, x+stride
        x = step(x)
        stride *= 3 if c == "O" else 1
        modulus *= 2
    D = 3**B
    n = D*(n*pow(D, -1, modulus) % modulus)+D*modulus
    x, prev, tripler, nodes = n, None, 1, 0
    for a in range(len(word)+1):
        if x < n or tripler < 2**a:
            raise ArithmeticError(("nonexpanding prefix", a, x))
        # Any first meeting uses an incoming last letter different from
        # the actual predecessor, unless this is the initial site.
        if a == 0:
            stack = [(x, 0)]
        elif prev % 2 == 0:
            stack = [((2*x-1)//3, 0)] if x % 3 == 2 else []
        else:
            stack = [(2*x, 1)]
        while stack:
            z, e = stack.pop()
            nodes += 1
            if not z > 0 or e > E:
                raise ArithmeticError(("invalid reverse vertex", a, z, e))
            if z < n:
                raise ArithmeticError(("smaller visitor", a, z, e))
            if z % 3 == 0:
                continue  # all earlier ancestors are larger doublings
            if e < E:
                stack.append((2*z, e+1))
            if z % 3 == 2:
                stack.append(((2*z-1)//3, e))
        if a == len(word):
            break
        if x % 2 != (word[a] == "O"):
            raise ArithmeticError(("wrong parity", a, x))
        prev, x = x, step(x)
        tripler *= 3 if prev % 2 else 1
    row = dict(E=E, r=r, tail=tail, K=K, J=J, B=B, n=n,
               end_clock=len(word), end=x, nodes=nodes)
    if mode == "staggered":
        row["previous_run"] = before
    elif mode == "equal":
        row["previous_run"] = K
    return row


if __name__ == "__main__":
    print(json.dumps(run(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3],
                         sys.argv[4] if len(sys.argv) == 5 else ""),
                     separators=(",", ":")))
