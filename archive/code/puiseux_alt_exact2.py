"""Exact Puiseux coefficients for [T2,T1,T2,T1] minimal polynomial.

G(u,y) = P(1-u,y), tacnode at (0,alpha), alpha = root of cub1.
A_{ab} = [u^a w^b] G(u, alpha+w),  w = y - alpha,  u = s^2.

Recursion (derived):
  E2:  A02 c1^2 = 0                     -> c1 = 0
  E4:  A02 c2^2 + A11 c2 + A20 = 0      -> perfect square, c2 = -A11/(2 A02)
  E6:  A02 c3^2 + A12 c2^2 + A03 c2^3 + A21 c2 + A30 = 0
       -> c3^2 = -(A12 c2^2 + A03 c2^3 + A21 c2 + A30)/A02   in Q(alpha)
  E7:  c3*(2 A02 c4 + 2 A12 c2 + 3 A03 c2^2 + A21) = 0
       -> c4 = -(2 A12 c2 + 3 A03 c2^2 + A21)/(2 A02)       in Q(alpha)

Amplitude: A = 3 c3 / (4 sqrt(pi))   (same transfer as period-3).
"""
import json, sys
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, '.')
import qalpha as Q
import mpmath as mp

mp.mp.dps = 120

def loadP(path='P4alt_exact.json'):
    d = json.load(open(path))
    P = {}
    for k, v in d.items():
        i, j = map(int, k.split(','))
        n, dn = v.split('/')
        P[(i, j)] = Fr(int(n), int(dn))
    return P

def qconst(r):
    return (Fr(r), Fr(0), Fr(0))

def embed(P):
    """p_{ij} (z^i y^j) -> Q(alpha) constant."""
    return qconst(P)

def Aab(P, a, b):
    """[u^a w^b] G(u, alpha+w) = sum_{i,j} p_ij (-1)^a C(i,a) C(j,b) alpha^{j-b}."""
    total = Q.qzero()
    sign = Fr(-1) ** a
    for (i, j), pij in P.items():
        if i < a or j < b:
            continue
        cf = sign * Fr(comb(i, a)) * Fr(comb(j, b)) * pij
        # alpha^{j-b}
        ap = qconst(Fr(1))
        for _ in range(j - b):
            ap = Q.qmul(ap, Q.ALPHA)
        term = Q.qscale(ap, cf)
        total = Q.qadd(total, term)
    return total

def qfloat(a, rho):
    return mp.mpf(int(a[0].numerator)) / mp.mpf(int(a[0].denominator)) \
         + rho * mp.mpf(int(a[1].numerator)) / mp.mpf(int(a[1].denominator)) \
         + rho ** 2 * mp.mpf(int(a[2].numerator)) / mp.mpf(int(a[2].denominator))

def main():
    P = loadP()
    rho = mp.findroot(lambda x: 4096 * x**3 + 1049760 * x**2 + 561201696 * x - 387420489,
                      mp.mpf('0.6894493655959'))
    print('alpha =', mp.nstr(rho, 30))

    # need A_ab for a+b <= 3 (a<=3 since u-deg<=11 but low orders only)
    need = [(0,2),(1,1),(0,3),(1,2),(0,1),(2,0),(2,1),(3,0),(1,0),(0,0)]
    A = {}
    for (a, b) in need:
        A[(a, b)] = Aab(P, a, b)
        print(f'A_{a}{b} = {A[(a,b)]}')
        print(f'      float = {mp.nstr(qfloat(A[(a,b)], rho), 25)}')

    A02, A11, A20 = A[(0,2)], A[(1,1)], A[(2,0)]
    A03, A12, A21, A30 = A[(0,3)], A[(1,2)], A[(2,1)], A[(3,0)]

    # --- E4 discriminant must be exactly 0 ---
    disc = Q.qsub(Q.qmul(A11, A11),
                  Q.qscale(Q.qmul(A02, A20), Fr(4)))
    print('\nE4 discriminant =', disc, ' zero?', Q.qis0(disc))

    # --- c2 ---
    two = qconst(Fr(2))
    c2 = Q.qmul(Q.qneg(A11), Q.qinv(Q.qscale(A02, Fr(2))))
    # verify E4 = 0
    e4 = Q.qadd(Q.qadd(Q.qmul(A02, Q.qmul(c2, c2)), Q.qmul(A11, c2)), A20)
    print('c2 =', c2)
    print('c2 float =', mp.nstr(qfloat(c2, rho), 30))
    print('E4 residual zero?', Q.qis0(e4))

    # --- c3^2 ---
    c2sq = Q.qmul(c2, c2)
    c2cu = Q.qmul(c2sq, c2)
    num3 = Q.qadd(Q.qadd(Q.qmul(A12, c2sq), Q.qmul(A03, c2cu)),
                  Q.qadd(Q.qmul(A21, c2), A30))
    q3 = Q.qmul(Q.qneg(num3), Q.qinv(A02))   # c3^2
    print('\nq3 = c3^2 =', q3)
    print('q3 float =', mp.nstr(qfloat(q3, rho), 30))

    # --- c4 ---
    num4 = Q.qadd(Q.qscale(Q.qmul(A12, c2), Fr(2)),
                  Q.qadd(Q.qscale(Q.qmul(A03, c2sq), Fr(3)), A21))
    c4 = Q.qmul(Q.qneg(num4), Q.qinv(Q.qscale(A02, Fr(2))))
    print('c4 =', c4)
    print('c4 float =', mp.nstr(qfloat(c4, rho), 30))

    # --- amplitude both signs ---
    q3f = qfloat(q3, rho)
    print('\nq3 =', mp.nstr(q3f, 30))
    if q3f > 0:
        sq = mp.sqrt(q3f)
        for sgn, tag in [(1, '+'), (-1, '-')]:
            Aamp = 3 * sgn * sq / (4 * mp.sqrt(mp.pi))
            print(f'c3 = {tag}sqrt(q3): |c3|={mp.nstr(sq,25)}  A={mp.nstr(Aamp,25)}')
        print('target A ~ -2.1855')
    else:
        print('q3 NEGATIVE under this embedding -> c3 imaginary? check branch')

if __name__ == '__main__':
    main()
