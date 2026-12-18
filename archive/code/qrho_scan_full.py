"""Definitive nullity scan: kernel of the FULL row system (all Mtot orders).

Near-miss relations fail at some order < Mtot, so they drop out of the
kernel when all rows are used.  Nonzero nullity => TRUE relation(s).
"""
import sys
from find_minpoly_qrho import (load_bp4, triple_to_fq, powers_mod_q,
                               build_rows_q, rref_nullvec, f_eval_mod)
from qrho_scan import split_primes

def nullity_full(q, rhoq, bs, dz, dy, Mtot):
    ncols = (dz + 1) * (dy + 1)
    B = [triple_to_fq(t, rhoq, q) for t in bs]
    Bp = powers_mod_q(B, dy, q, Mtot)
    rows = build_rows_q(Bp, dz, dy, list(range(Mtot)))
    pivcols, R = rref_nullvec(rows, ncols, q)
    return ncols - len(pivcols)

def main():
    bs = load_bp4()
    Mtot = len(bs)
    print('terms:', Mtot)
    gps = split_primes(2)
    print('primes:', [q for q, r in gps])
    q, rhos = gps[0]
    # focused grid around the near-miss
    for dz in range(12, 22):
        row = []
        for dy in range(9, 17):
            ncols = (dz + 1) * (dy + 1)
            if ncols >= Mtot - 10:
                row.append('  -  ')
                continue
            nu = nullity_full(q, rhos[0], bs, dz, dy, Mtot)
            row.append(f'{nu:3d}' if nu else '  .  ')
        print(f'dz={dz:2d}: ' + ' '.join(row))
    print('cols dy=9..16')

if __name__ == '__main__':
    main()
