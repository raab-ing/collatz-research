"""Nullity scan for [T2,T2,T1,T1] minimal polynomial over Q(rho).
For each (dz,dy) box and each split prime, count nullity of the
coefficient matrix per root.  Minimal box -> nullity 1 on all roots.
"""
import sys
from find_minpoly_qrho import (load_bp4, triple_to_fq, powers_mod_q,
                               build_rows_q, rref_nullvec, f_eval_mod)

def isprime(n):
    if n < 2: return False
    for p in range(2, int(n**0.5) + 1):
        if n % p == 0: return False
    return True

def split_primes(k, start=1000003):
    out = []
    c = start
    while len(out) < k:
        if isprime(c):
            rts = [x for x in range(c) if f_eval_mod(x, c) == 0]
            if len(rts) == 3:
                out.append((c, rts))
        c += 2
    return out

def nullity_for(q, rhoq, bs, dz, dy, Mtot):
    ncols = (dz + 1) * (dy + 1)
    Msolve = min(Mtot, ncols + 40)
    B = [triple_to_fq(t, rhoq, q) for t in bs]
    Bp = powers_mod_q(B, dy, q, Mtot)
    rows = build_rows_q(Bp, dz, dy, list(range(Msolve)))
    pivcols, R = rref_nullvec(rows, ncols, q)
    return ncols - len(pivcols)

def main():
    bs = load_bp4()
    Mtot = len(bs)
    print('terms:', Mtot)
    gps = split_primes(3)
    print('split primes:', [(q, r) for q, r in gps])
    # scan boxes
    for dz in range(6, 17):
        row = []
        for dy in range(4, 14):
            ncols = (dz + 1) * (dy + 1)
            if ncols + 40 > Mtot:
                row.append('  -  ')
                continue
            nus = []
            for q, rhos in gps[:1]:  # one prime, first root only for speed
                nus.append(nullity_for(q, rhos[0], bs, dz, dy, Mtot))
            row.append(f'{nus[0]:3d}' if nus else 'err')
        print(f'dz={dz:2d}: ' + ' '.join(row))
    print('cols: dy=4..13')

if __name__ == '__main__':
    main()
