"""Exact rational reconstruction of minimal polynomial for [T2,T1,T2,T1].
Same pipeline as reconstruct_minpoly.py but reads bp4alt_exact.txt.
"""
import sys, json
from fractions import Fraction as Fr
from find_minpoly import solve_box, load_bp
from reconstruct_minpoly import crt_pair, rat_recon

PATH = 'bp4alt_exact.txt'
OUT = 'P4alt_exact.json'

def main(dz, dy, nprimes):
    res, ncols, _ = solve_box(dz, dy, nprimes=nprimes, path=PATH)
    print('primes used:', len(res))
    if len(res) < 2:
        print('need >=2 primes'); return
    acc = [0] * ncols
    M = 1
    for q, v in res:
        for k in range(ncols):
            t = ((v[k] - acc[k]) * pow(M % q, -1, q)) % q
            acc[k] = acc[k] + M * t
        M *= q
    print('CRT modulus digits:', len(str(M)))
    P = {}
    for k in range(ncols):
        j, i = divmod(k, dz + 1)
        cf = rat_recon(acc[k], M)
        if cf:
            P[(i, j)] = cf
    # verify exactly
    bs = load_bp(PATH)
    Mcheck = min(80, len(bs))
    Bser = bs[:Mcheck]
    Bp = [[Fr(1)] + [Fr(0)] * (Mcheck - 1)]
    for j in range(1, dy + 1):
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
    out = {f'{i},{j}': f'{cf.numerator}/{cf.denominator}' for (i, j), cf in sorted(P.items())}
    json.dump(out, open(OUT, 'w'))
    print('saved', OUT, 'with', len(P), 'terms')
    for (i, j), cf in sorted(P.items()):
        print(f'  z^{i} y^{j}: {cf}')

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 8)
