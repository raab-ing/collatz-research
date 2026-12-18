"""Replay one member of each expanding paired-return cylinder for t=0..12."""

import json

BASE = 1465
LIMIT = 12


def shortcut(x):
    return (3*x+1)//2 if x % 2 else x//2


def witness(t):
    modulus = 2**(t+3)
    wanted = 2**t * (117*pow(3, -t, 8) % 8)
    lift = ((wanted-117)*pow(81, -1, modulus)) % modulus
    x = BASE + 2**10*lift
    X, Y, p, q = x, 9*x-1, 0, 0
    for h in range(1, 14+t):
        p += X % 2
        q += Y % 2
        X, Y = shortcut(X), shortcut(Y)
        if p == q and Y == 9*X-1:
            return dict(t=t, x=x, clock=h, odds=p, endpoint=X,
                        expands_coeff=3**p > 2**h)
    return dict(t=t, x=x, first_return=None)


if __name__ == "__main__":
    print(json.dumps([witness(t) for t in range(LIMIT+1)], indent=2))
