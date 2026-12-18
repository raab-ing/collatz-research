"""Replay unequal-clock factors and a surviving 19-adic factor missed by every sign cut."""
from math import gcd


def offset(word):
    s = c = 0
    for a in word:
        c = 3*c+2**s
        s += a
    return c


def v19(n):
    exponent = 0
    while n % 19 == 0:
        n //= 19
        exponent += 1
    return exponent


for t in range(1, 8):
    u, v = (5,), (t, 8-t)
    A1, B1, A2, B2 = 32, 3, 256, 9
    G = gcd(A1+B1, A2+B2)
    D = A1*A2-B1*B2
    N = B2*offset(u)+A1*offset(v)
    if G != 5 or gcd(G, N) != 1:
        raise ArithmeticError("unequal-clock survivor mismatch")
print("Unequal-clock cuts: all 7 words (5,t,8-t) retain the factor 5.")


def replay(r, k, e):
    s = r+2*k
    u = [1+2*((j+1)*k//r-j*k//r) for j in range(r)]
    m = 9*19**(e-1)
    R, S = m*r, m*s
    D = 2**S-3**R
    tail = u[:]
    swaps = [j for j in range(r-1) if u[j:j+2] == [1, 3]][:2]
    if len(swaps) != 2:
        raise ArithmeticError("not enough internal rises")
    for swap_count, j in enumerate(swaps, 1):
        tail[j:j+2] = [3, 1]
        w = u*(m-1)+tail
        N = offset(w)
        if N % 19:
            break
    else:
        raise ArithmeticError("both swap counts vanished modulo 19")
    if D <= 0 or D % 19**e or any(
        all(w[j] == w[j % d] for j in range(R))
        for d in range(1, R//2+1) if R % d == 0
    ):
        raise ArithmeticError("nonpositive or nonprimitive cycle, or missing raw prime power")
    p = 1
    states = {p}
    n = lo = N
    inv2 = pow(2, -1, 19)
    for a in w:
        p = p*3*pow(inv2, a, 19) % 19
        states.add(p)
        n, rem = divmod(3*n+D, 2**a)
        if rem or n % 2 == 0:
            raise ArithmeticError("inexact continuation")
        lo = min(lo, n)
    if n != N or p != 1 or any((19-v) % 19 in states for v in states):
        raise ArithmeticError("nonclosure or a negative-slope split")
    b = D//gcd(D, N)
    print(r, s, e, R, swap_count, v19(D), v19(b), len(states), lo//D)


print("r s requested_exponent least_period swaps v19_D v19_b prefix_multiplier_count floor_minimum")
for params in ((17,5,1), (41,12,2), (253,74,1), (971,284,1)):
    replay(*params)
