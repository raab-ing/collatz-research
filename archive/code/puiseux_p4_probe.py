"""Numerical Puiseux probe for [T2,T2,T1,T1] using exact bp4_exact.txt.

b_p = (c0,c1,c2) triple = c0 + c1 rho + c2 rho^2, rho root of
4 rho^3 + 12 rho^2 + 39 rho + 4 = 0 (real root ~ -0.1059).

B(z) = sum b_p z^p evaluated at z = 1 - s^2 to high precision,
then linear least-squares fit y(s) = alpha + c2 s^2 + c3 s^3 + ... + cK s^K
(c1 = 0 by universality).  Goal: c3 numerically -> test c3^2 rational/surd.
"""
import sys
from fractions import Fraction as Fr
import mpmath as mp

EVAL_DPS = 600
mp.mp.dps = EVAL_DPS

def load(path='bp4_exact.txt'):
    out = []
    for line in open(path):
        f = line.split()
        if len(f) < 4:
            continue
        try:
            p = int(f[0])
            t = []
            for x in f[1:4]:
                n, d = x.split('/')
                t.append(Fr(int(n), int(d)))
            out.append((p, t))
        except Exception:
            continue  # partial last line while job writes
    return out

def frac_mpf(fr):
    return mp.mpf(fr.numerator) / mp.mpf(fr.denominator)

def main():
    data = load()
    print('terms:', len(data), 'max p:', data[-1][0])
    rho = mp.findroot(lambda x: 4 * x**3 + 12 * x**2 + 39 * x + 4,
                      mp.mpf('-0.1058'))
    print('rho =', mp.nstr(rho, 30))
    rho2 = rho * rho

    vals = []
    for p, t in data:
        v = frac_mpf(t[0]) + rho * frac_mpf(t[1]) + rho2 * frac_mpf(t[2])
        vals.append(v)
    print('b_1..b_4 =', [mp.nstr(vals[p], 12) for p in range(1, 5)])

    N = len(vals)
    ss = [mp.mpf(x) / 100 for x in
          [18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48]]
    B = []
    for s in ss:
        z = 1 - s * s
        y = mp.fsum(vals[p] * z**p for p in range(N))
        # crude tail bound
        tail = abs(vals[-1]) * abs(z) ** (N - 1) / max(mp.mpf('1e-30'), 1 - abs(z))
        B.append(y)
        print(f's={mp.nstr(s,4)} z={mp.nstr(z,8)} B={mp.nstr(y,22)} tail<~{mp.nstr(tail,3)}')

    # least squares at moderate precision
    mp.mp.dps = 150
    S = [mp.mpf(s) for s in ss]
    Y = [mp.mpf(b) for b in B]
    K = 14
    ms = [0] + list(range(2, K + 1))
    nv = len(ms)
    M = mp.matrix(len(S), nv)
    for i, s in enumerate(S):
        for j, m in enumerate(ms):
            M[i, j] = s ** m
    Mt = M.transpose()
    G = Mt * M
    rhs = Mt * mp.matrix(Y)
    sol = mp.lu_solve(G, rhs)
    resid = M * sol - mp.matrix(Y)
    print('fit residual max:', mp.nstr(max(abs(x) for x in resid), 5))
    for j, m in enumerate(ms):
        print(f'c{m} = {mp.nstr(sol[j], 25)}')
    # c3^2 candidate
    c3 = sol[ms.index(3)]
    print('c3^2 =', mp.nstr(c3 * c3, 30))
    print('c3   =', mp.nstr(c3, 30))

if __name__ == '__main__':
    main()
