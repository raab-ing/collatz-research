# Minimal polynomial of B(z) = sum b_p z^p for period-4 [T2,T2,T1,T1]
# where b_p in Q(rho), rho^3 = -1 - (39/4) rho - 3 rho^2
# (i.e. 4 rho^3 + 12 rho^2 + 39 rho + 4 = 0).
#
# Each b_p is stored as "p c0 c1 c2" with c_i rationals (num/den),
# meaning b_p = c0 + c1 rho + c2 rho^2.
#
# For primes q where f(x)=4x^3+12x^2+39x+4 has a root mod q, rho maps
# to that root and each triple becomes an element of F_q.  A rational
# relation P(z,B)=0 over Q reduces mod q under this embedding, so the
# usual null-vector + CRT + rational-reconstruction pipeline applies.
from fractions import Fraction as Fr
import sys

MOD = [4, 12, 39, 4]  # ascending powers: 4 + 39 x + 12 x^2 + 4 x^3

def load_bp4(path='bp4_exact.txt'):
    """Return list bs where bs[p] = (c0,c1,c2) triples of Fractions.
    File lines are 'p c0 c1 c2' with p the z-exponent (p=0 is B(0)=1)."""
    bs = []
    for line in open(path):
        parts = line.split()
        if len(parts) < 4:
            continue
        p = int(parts[0])
        assert p == len(bs), (p, len(bs))
        trip = []
        for t in parts[1:4]:
            if '/' in t:
                n, d = t.split('/')
                trip.append(Fr(int(n), int(d)))
            else:
                trip.append(Fr(int(t), 1))
        bs.append(tuple(trip))
    return bs

def f_eval_mod(x, q):
    return (4 + 39 * x + 12 * x * x + 4 * x * x * x) % q

def find_rho_mod(q):
    """Find a root of f mod q by enumeration; None if no root."""
    for x in range(q):
        if f_eval_mod(x, q) == 0:
            return x
    return None

def triple_to_fq(t, rhoq, q):
    c0, c1, c2 = t
    return ((c0.numerator % q) * pow(c0.denominator % q, q - 2, q)
            + ((c1.numerator % q) * pow(c1.denominator % q, q - 2, q)) % q * rhoq
            + ((c2.numerator % q) * pow(c2.denominator % q, q - 2, q)) % q * rhoq * rhoq) % q

def series_mul_mod_q(a, b, q, M):
    out = [0] * M
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), M - i)
        for j in range(lim):
            bj = b[j]
            if bj:
                out[i + j] = (out[i + j] + ai * bj) % q
    return out

def powers_mod_q(B, dy, q, M):
    Bp = [[1] + [0] * (M - 1)]
    for j in range(1, dy + 1):
        Bp.append(series_mul_mod_q(Bp[-1], B, q, M))
    return Bp

def build_rows_q(Bp, dz, dy, row_indices):
    ncols = (dz + 1) * (dy + 1)
    rows = []
    for m in row_indices:
        row = [0] * ncols
        imax = min(dz, m)
        for i in range(imax + 1):
            mm = m - i
            for j in range(dy + 1):
                row[j * (dz + 1) + i] = Bp[j][mm]
        rows.append(row)
    return rows

def verify_vec_q(Bp_all, dz, dy, v, q, Mcheck):
    for m in range(Mcheck):
        acc = 0
        imax = min(dz, m)
        for i in range(imax + 1):
            mm = m - i
            for j in range(dy + 1):
                cij = v[j * (dz + 1) + i]
                if cij:
                    acc = (acc + cij * Bp_all[j][mm]) % q
        if acc % q:
            return False, m
    return True, Mcheck

def rref_nullvec(rows, ncols, q):
    A = [r[:] for r in rows]
    nrow = len(A)
    pivcols = []
    r = 0
    for col in range(ncols):
        piv = -1
        for rr in range(r, nrow):
            if A[rr][col] % q:
                piv = rr
                break
        if piv < 0:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][col] % q, q - 2, q)
        A[r] = [(v * inv) % q for v in A[r]]
        for rr in range(nrow):
            if rr != r and A[rr][col] % q:
                f = A[rr][col] % q
                A[rr] = [(v - f * w) % q for v, w in zip(A[rr], A[r])]
        pivcols.append(col)
        r += 1
        if r == nrow:
            break
    return pivcols, A[:r]

def nullvec_from_rref(pivcols, R, ncols, q, free_idx):
    v = [0] * ncols
    v[free_idx] = 1
    for i, col in enumerate(pivcols):
        v[col] = (-R[i][free_idx]) % q
    return v

# primes to try (must have f root mod q); we'll filter by find_rho_mod
SMALL_PRIMES = [101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
                151, 157, 163, 167, 173, 179, 181, 191, 193, 197,
                199, 211, 223, 227, 229, 233, 239, 241, 251, 257,
                263, 269, 271, 277, 281, 283, 293, 307, 311, 313]
MED_PRIMES = [1000003, 1000033, 1000037, 1000039, 1000081, 1000099,
              1000117, 1000121, 1000133, 1000151, 1000159, 1000171,
              1000183, 1000187, 1000193, 1000199, 1000211, 1000231,
              1000247, 1000253]

def good_primes(qs):
    out = []
    for q in qs:
        r = find_rho_mod(q)
        if r is not None:
            out.append((q, r))
    return out

def solve_box_q(dz, dy, path='bp4_exact.txt', primes=None, verbose=True):
    bs = load_bp4(path)
    Mtot = len(bs)
    ncols = (dz + 1) * (dy + 1)
    Msolve = min(Mtot, ncols + 40)
    rowidx = list(range(Msolve))
    if primes is None:
        primes = good_primes(SMALL_PRIMES + MED_PRIMES)
    results = []
    for q, rhoq in primes:
        B = [triple_to_fq(t, rhoq, q) for t in bs[:Mtot]]
        Bp = powers_mod_q(B, dy, q, Mtot)
        rows = build_rows_q(Bp, dz, dy, rowidx)
        pivcols, R = rref_nullvec(rows, ncols, q)
        free = [c for c in range(ncols) if c not in pivcols]
        if len(free) != 1:
            if verbose:
                print(f'  q={q}: nullity {len(free)} -- skip')
            continue
        v = nullvec_from_rref(pivcols, R, ncols, q, free[0])
        ok, chk = verify_vec_q(Bp, dz, dy, v, q, Mtot)
        if not ok:
            if verbose:
                print(f'  q={q}: candidate fails at order {chk}')
            continue
        results.append((q, v))
        if verbose:
            nz = sum(1 for x in v if x)
            print(f'  q={q}: VERIFIED nullvec, {nz} nonzero, checked {Mtot} orders')
    return results, ncols, dz

if __name__ == '__main__':
    dz, dy = int(sys.argv[1]), int(sys.argv[2])
    gp = good_primes(SMALL_PRIMES + MED_PRIMES)
    print(f'{len(gp)} good primes (f has root mod q)')
    res, ncols, dz = solve_box_q(dz, dy, primes=gp)
    print('primes succeeded:', len(res))
