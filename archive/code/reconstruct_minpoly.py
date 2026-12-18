"""Exact rational reconstruction of the minimal polynomial of B(z).

Uses find_minpoly.solve_box to get per-prime nullspace vectors, combines them
by CRT, then rational-reconstructs each coefficient. Verifies the result
literally against the exact rational b_p series.
"""
import sys
from fractions import Fraction as Fr

from find_minpoly import solve_box, load_bp


def crt_pair(a1, m1, a2, m2):
    # returns x mod m1*m2 with x=a1 mod m1, x=a2 mod m2 (m1,m2 coprime)
    t = ((a2 - a1) * pow(m1, -1, m2)) % m2
    return a1 + m1 * t, m1 * m2


def rat_recon(x, M):
    """Find a/b with a/b == x mod M, |a|,b small (extended Euclid)."""
    # extended gcd on (M, x)
    r0, r1 = M, x % M
    s0, s1 = 0, 1  # coefficient of x
    bound = int(M ** 0.5)
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    # r1/s1 ~ x/M ... we want a/b = x mod M i.e. a = x*b mod M
    # standard: a/b = r1/s1 (mod M)
    a, b = r1, s1
    if b < 0:
        a, b = -a, -b
    g = __import__('math').gcd(abs(a), abs(b))
    return Fr(a // g, b // g)


def main(dz, dy, nprimes):
    res, ncols, _ = solve_box(dz, dy, nprimes=nprimes)
    print('primes used:', len(res))
    if len(res) < 2:
        print('need >=2 primes'); return
    # CRT combine all primes (incremental)
    acc = [0] * ncols
    M = 1
    for q, v in res:
        for k in range(ncols):
            t = ((v[k] - acc[k]) * pow(M % q, -1, q)) % q
            acc[k] = acc[k] + M * t
        M *= q
    print('CRT modulus digits:', len(str(M)))
    # rational reconstruction
    P = {}
    for k in range(ncols):
        j, i = divmod(k, dz + 1)  # column index = j*(dz+1)+i per build_rows
        cf = rat_recon(acc[k], M)
        if cf:
            P[(i, j)] = cf
    # verify exactly against rational series
    bs = load_bp()  # already [1, b1, b2, ...]
    # B(z) = 1 + sum b_p z^p ; P(z,B) must vanish as formal series
    Mcheck = 80
    Bser = bs[:Mcheck]
    Bp = [[Fr(1)] + [Fr(0)] * (Mcheck - 1)]
    for j in range(1, dy + 1):
        # multiply series Bp[-1] by Bser
        out = [Fr(0)] * Mcheck
        for a in range(Mcheck):
            if Bp[-1][a] == 0:
                continue
            for b in range(Mcheck - a):
                out[a + b] += Bp[-1][a] * Bser[b]
        Bp.append(out)
    bad = None
    for m in range(Mcheck):
        tot = Fr(0)
        for (i, j), cf in P.items():
            # z^i * B^j contributes to order m: need B^j coeff at m-i
            mm = m - i
            if 0 <= mm < Mcheck:
                tot += cf * Bp[j][mm]
        if tot != 0:
            bad = (m, tot)
            break
    if bad:
        print('VERIFY FAIL at order', bad)
    else:
        print('VERIFY OK: P(z,B(z)) == 0 exactly through order', Mcheck - 1)
    # save exact
    import json
    out = {f'{i},{j}': f'{cf.numerator}/{cf.denominator}' for (i, j), cf in sorted(P.items())}
    json.dump(out, open('P_exact.json', 'w'))
    print('saved P_exact.json with', len(P), 'terms')
    for (i, j), cf in sorted(P.items()):
        print(f'  z^{i} y^{j}: {cf}')


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 6)
