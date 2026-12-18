"""Chebyshev-basis Puiseux probe for [T2,T2,T1,T1].

Fit y(s) = sum d_n T_n(x(s)) on s in [a,b] via discrete Chebyshev
transform at Chebyshev nodes (well-conditioned), then convert the
Chebyshev series to monomial coefficients c_m in s.
"""
import sys
from fractions import Fraction as Fr
import mpmath as mp
from puiseux_p4_probe import load, frac_mpf

def cheb_coeffs_T(nmax):
    """T_n(x) as coefficient lists in x, n=0..nmax. Exact integer lists."""
    T = [[1], [0, 1]]
    for n in range(1, nmax):
        # T_{n+1} = 2x T_n - T_{n-1}
        prev = [0] + [2 * c for c in T[n]]
        cur = T[n - 1]
        L = max(len(prev), len(cur))
        prev += [0] * (L - len(prev))
        cur = cur + [0] * (L - len(cur))
        T.append([p - c for p, c in zip(prev, cur)])
    return T

def polymul_x_shift(coeffs, mid, half):
    """Given poly p(x) coeffs low->high, return coeffs of p((s-mid)/half) in s."""
    # x = (s - mid)/half = (1/half) s - mid/half
    # p(x) = sum_k c_k x^k ; x^k = ((s-mid)/half)^k
    out = [mp.mpf(0)] * (len(coeffs))
    # build powers of x in s
    # x^k = (s/half - mid/half)^k = half^{-k} (s - mid)^k
    # (s-mid)^k = sum_j C(k,j) s^j (-mid)^{k-j}
    for k, ck in enumerate(coeffs):
        if ck == 0:
            continue
        for j in range(k + 1):
            out[j] += ck * mp.mpf(__import__('math').comb(k, j)) \
                      * (-mid) ** (k - j) / half ** k
    return out

def main():
    data = load()
    print('terms:', len(data), 'max p:', data[-1][0])
    rho = mp.findroot(lambda x: 4 * x**3 + 12 * x**2 + 39 * x + 4,
                      mp.mpf('-0.1058'))
    rho2 = rho * rho
    vals = [frac_mpf(t[0]) + rho * frac_mpf(t[1]) + rho2 * frac_mpf(t[2])
            for p, t in data]
    N = len(vals)

    # ---- choose s-window and Chebyshev nodes ----
    a, b = mp.mpf('0.16'), mp.mpf('0.42')
    mid, half = (a + b) / 2, (b - a) / 2
    M = 48          # nodes
    K = 22          # chebyshev degree
    thetas = [mp.pi * (j + mp.mpf('0.5')) / M for j in range(M)]
    xs = [mp.cos(t) for t in thetas]
    ss = [mid + half * x for x in xs]

    # ---- B(z) at each node ----
    mp.mp.dps = 500
    Y = []
    for s in ss:
        z = 1 - s * s
        y = mp.fsum(vals[p] * z**p for p in range(N))
        Y.append(y)
    print('B computed, sample:', mp.nstr(Y[0], 20))

    # ---- discrete Chebyshev transform: d_n = (2/M) sum_j y_j T_n(x_j) w_n ----
    mp.mp.dps = 200
    d = []
    for n in range(K + 1):
        acc = mp.mpf(0)
        for j in range(M):
            Tn = mp.cos(n * thetas[j])
            acc += Y[j] * Tn
        w = mp.mpf('0.5') if n == 0 else mp.mpf(1)
        d.append(2 * acc * w / M)

    # ---- convert: y(s) = sum_n d_n T_n(x(s)), x=(s-mid)/half ----
    Tc = cheb_coeffs_T(K)
    c = [mp.mpf(0)] * (K + 1)
    for n in range(K + 1):
        # T_n(x) -> poly in s
        ps = polymul_x_shift([mp.mpf(v) for v in Tc[n]], mid, half)
        for j, v in enumerate(ps):
            if j <= K:
                c[j] += d[n] * v
    # c[m] = coefficient of s^m ; c0=alpha, c1 should be ~0
    print('alpha (c0) =', mp.nstr(c[0], 25))
    print('c1 (should~0) =', mp.nstr(c[1], 8))
    for m in range(2, K + 1):
        print(f'c{m} = {mp.nstr(c[m], 25)}')
    c3 = c[3]
    print('c3 =', mp.nstr(c3, 30))
    print('c3^2 =', mp.nstr(c3 * c3, 30))

if __name__ == '__main__':
    main()
