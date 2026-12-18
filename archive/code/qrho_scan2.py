"""Two-phase nullity scan for [T2,T2,T1,T1] minimal poly over Q(rho).

Phase 1: kernel with rows = min(Mtot, ncols+150) -- filters near-misses
breaking before that order; cheap enough for a grid.
Phase 2 (manual): survivors verified with ALL Mtot rows.
Bp (powers B^j) cached per dy.
"""
import sys
from find_minpoly_qrho import (load_bp4, triple_to_fq, powers_mod_q,
                               build_rows_q, rref_nullvec, f_eval_mod)
from qrho_scan import split_primes

def main():
    bs = load_bp4()
    Mtot = len(bs)
    print('terms:', Mtot, flush=True)
    gps = split_primes(2)
    q, rhos = gps[0]
    print('prime:', q, 'root:', rhos[0], flush=True)
    B = [triple_to_fq(t, rhos[0], q) for t in bs]
    for dy in range(9, 17):
        Bp = powers_mod_q(B, dy, q, Mtot)
        row = []
        for dz in range(12, 22):
            ncols = (dz + 1) * (dy + 1)
            if ncols + 150 > Mtot:
                row.append('  -  ')
                continue
            rows = build_rows_q(Bp, dz, dy, list(range(min(Mtot, ncols + 150))))
            pivcols, R = rref_nullvec(rows, ncols, q)
            nu = ncols - len(pivcols)
            row.append(f'{nu:3d}' if nu else '  .  ')
            print(f'  dz={dz} dy={dy} nullity={nu}', flush=True)
        print(f'dy={dy:2d}: ' + ' '.join(row), flush=True)
    print('rows dz=12..21, cols dy=9..16')

if __name__ == '__main__':
    main()
