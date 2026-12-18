"""Construct positive primitive rational words passing fixed raw divisibility tests."""
from math import gcd

INPUTS = [(35, 5, 8), (35, 41, 65), (35, 306, 485), (77, 306, 485)]


def run(q, r, s):
    u = [(j+1)*s//r - j*s//r for j in range(r)]
    v = u[1:] + u[:1]
    t, c = 1, 0
    for a in u:
        inv = pow(2**a, -1, q)
        t, c = 3*t*inv % q, (3*c+1)*inv % q
    T, C = t, c
    order = 1
    while (T, C) != (1, 0) and order < q*q:
        T, C = t*T % q, (t*C+c) % q
        order += 1
    if (T, C) != (1, 0):
        raise ArithmeticError("affine order exceeds group-size bound")
    m = order*((3+order-1)//order)
    w = u*m + v*m
    R = len(w)
    D = (1 << sum(w))-3**R
    if D <= 0 or D % q or any(
        all(w[j] == w[j % d] for j in range(R))
        for d in range(1, R//2+1) if R % d == 0
    ):
        raise ArithmeticError("nonpositive, nonprimitive, or failed raw denominator")
    k = N = 0
    for a in w:
        N = 3*N + (1 << k)
        k += a
    n = lo = hi = N
    b = D//gcd(D, N)
    for a in w:
        if n % q:
            raise ArithmeticError("rotation failed raw numerator")
        n, remainder = divmod(3*n+D, 1 << a)
        if remainder or n % 2 == 0:
            raise ArithmeticError("invalid exact odd return")
        lo, hi = min(n, lo), max(n, hi)
    if n != N or b <= 1 or 4*R*b <= 3**((m-2)*r+1):
        raise ArithmeticError("closure or reduced-denominator lower bound failed")
    print(q, r, s, m, R, lo//D, (hi-lo)//D, b.bit_length())


print("Q r s M least_period floor_minimum floor_diameter denominator_bits")
for inputs in INPUTS:
    run(*inputs)
