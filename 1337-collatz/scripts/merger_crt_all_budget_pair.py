#!/usr/bin/env python3
"""Check exact single-rise cut predictions and the uncapped-parameter two-rise family."""
import json


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def cylinder(word, B):
    n, x, stride, mod = 0, 0, 1, 1
    for a in word:
        if x % 2 != (a == "O"):
            n, x = n+mod, x+stride
        mod *= 2
        stride *= 3 if a == "O" else 1
        x = T(x)
    Q = 3**B
    return Q*((n*pow(Q, -1, mod)) % mod)+Q*mod


def smaller(y, n, cap):
    nodes, stack = 0, [(y, 0)]
    while stack:
        z, e = stack.pop()
        nodes += 1
        if z < n:
            return True, nodes
        if z % 3 == 0:
            continue
        if e < cap:
            stack.append((2*z, e+1))
        if z % 3 == 2:
            stack.append(((2*z-1)//3, e))
    return False, nodes


def offset_word(word):
    b = 0
    for i, c in enumerate(word):
        b = 3*b if c == "O" else b+2**i
    return b


def cut_exponents(word, cap):
    a, L = word.count("O"), len(word)
    result, stack = set(), [(offset_word(word), 2**L, 0, 0)]
    while stack:
        b, den, f, q = stack.pop()
        if b < 0:
            continue
        if den == 1:
            if b == 0 and q > a:
                result.add(q-a)
            continue
        if f < cap:
            stack.append((b-den//2, den//2, f+1, q))
        if b % 3 == 0:
            stack.append((b//3, den//2, f, q+1))
    return sorted(result)


def run(E, suffix, pair):
    M = len(suffix)
    K = 3*E+3*M+2
    word = ("O"*(K+4)+"E" if pair else "")+"O"*K+"E"+suffix
    n = cylinder(word, 2*E)
    x, nodes, witnesses = n, 0, []
    for a in range(len(word)+1):
        if x < n:
            raise ArithmeticError(("original descent", a))
        predicted = ([] if pair or a <= K
                     else cut_exponents("E"+suffix[:a-K-1], E))
        found, spent = smaller(x, n, E)
        nodes += spent
        if found != bool(predicted):
            raise ArithmeticError(("cut prediction mismatch", a, predicted))
        if found:
            witnesses.append([a, predicted])
        if a < len(word):
            if x % 2 != (word[a] == "O"):
                raise ArithmeticError(("wrong parity", a))
            x = T(x)
    return dict(E=E, suffix=suffix, pair=pair, K=K, n=n,
                clock=len(word), nodes=nodes, predicted_witnesses=witnesses)


if __name__ == "__main__":
    for E, suffix in ((2, "EEO"), (5, "EEEEEEEOEOO"), (7, "EOEEOOEEEE")):
        for pair in (False, True):
            print(json.dumps(run(E, suffix, pair), separators=(",", ":")))
