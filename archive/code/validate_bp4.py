# Validate exact Q(rho) triples against the converged float64 oracle.
# For each term p, evaluate b_p = c0 + c1*rho + c2*rho^2 at rho_real
# (mpmath dps=50) and compare to float64 b_p[p] (N-independent, converged).
# Usage: python validate_bp4.py <triples_file> [pmax_check]
import sys
import numpy as np
import mpmath as mp
from fractions import Fraction as Fr

mp.mp.dps = 60
RHO = mp.mpf('-0.1058925430250177153307919')  # real root of 4r^3+12r^2+39r+4

def load_triples(path):
    bs = []
    for line in open(path):
        parts = line.split()
        if len(parts) < 4:
            continue
        trip = []
        for t in parts[1:4]:
            if '/' in t:
                n, d = t.split('/')
                trip.append(mp.mpf(int(n)) / mp.mpf(int(d)))
            else:
                trip.append(mp.mpf(int(t)))
        bs.append(tuple(trip))
    return bs

def eval_rho(t):
    c0, c1, c2 = t
    return c0 + c1 * RHO + c2 * RHO * RHO

def main(path, pmax=10**9):
    bs = load_triples(path)
    oracle = np.load('bp4_ld_8000.npy')  # float64 b_p, converged
    bad = []
    n = min(len(bs), pmax + 1)
    for p in range(n):
        if p >= len(oracle):
            break
        v = eval_rho(bs[p])
        ref = mp.mpf(float(oracle[p]))
        denom = max(abs(ref), mp.mpf('1e-30'))
        rel = abs(v - ref) / denom
        if rel > mp.mpf('1e-9'):
            bad.append((p, mp.nstr(rel, 3)))
    print(f'checked {n} terms vs float64 oracle')
    if bad:
        print('MISMATCHES (p, relerr):', bad[:30], '... total', len(bad))
    else:
        print('all terms match float64 oracle to <1e-9')

if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10**9)
