# Determine the minimal polynomial of B(z) = sum b_p z^p over Q(z)
# using the exact rational series coefficients (bp_exact.txt, p=1..499).
#
# P(z,B) = sum_{i<=dz, j<=dy} c[i][j] z^i B^j = 0  as formal series.
# Solve the null vector mod several primes on a row subset, verify on all
# rows, then CRT + rational reconstruction.
from fractions import Fraction as Fr
import sys

def load_bp(path='bp_exact.txt'):
    bs = [Fr(1)]  # B(z) = 1 + sum_{p>=1} b_p z^p  (B(0)=G(1,1;0)=1)
    for line in open(path):
        parts = line.split()
        p = int(parts[0])
        assert p == len(bs), (p, len(bs))
        bs.append(Fr(parts[1]))
    return bs

def series_mul_mod(a, b, q, M):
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

def powers_mod(B, dy, q, M):
    Bp = [[1] + [0] * (M - 1)]
    for j in range(1, dy + 1):
        Bp.append(series_mul_mod(Bp[-1], B, q, M))
    return Bp

def rref_nullvec(rows, ncols, q):
    """Return (pivot_cols, rref_rows) after Gauss-Jordan; nullspace basis."""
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

def build_rows(Bp, dz, dy, row_indices):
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

def verify_vec(Bp_all, dz, dy, v, q, Mcheck):
    # check sum c_ij z^i B^j vanishes for series orders 0..Mcheck-1
    ncols = (dz + 1) * (dy + 1)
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

PRIMES = [2305843009213693951, 2305843009213693901,
          2147483647, 2147483629, 2147483587, 2147483579,
          1000000007, 1000000009, 998244353,
          469762049, 167772161, 754974721,
          32416190071, 999999937, 999999893, 999999883]

def solve_box(dz, dy, M=None, nprimes=None, verbose=True, path='bp_exact.txt'):
    bs = load_bp(path)
    Mtot = len(bs) if M is None else min(M, len(bs))
    ncols = (dz + 1) * (dy + 1)
    # rows to use for solving: ncols + 30 (enough to pin nullity=1 generically)
    Msolve = min(Mtot, ncols + 40)
    rowidx = list(range(Msolve))
    primes = PRIMES[:nprimes] if nprimes else PRIMES
    results = []
    for q in primes:
        B = [(b.numerator % q) * pow(b.denominator % q, q - 2, q) % q for b in bs[:Mtot]]
        Bp = powers_mod(B, dy, q, Mtot)
        rows = build_rows(Bp, dz, dy, rowidx)
        pivcols, R = rref_nullvec(rows, ncols, q)
        free = [c for c in range(ncols) if c not in pivcols]
        if len(free) != 1:
            if verbose:
                print(f'  q={q}: nullity {len(free)} -- skip')
            continue
        # build candidate from each free var (only 1) and verify on ALL rows
        v = nullvec_from_rref(pivcols, R, ncols, q, free[0])
        ok, chk = verify_vec(Bp, dz, dy, v, q, Mtot)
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
    res, ncols, dz = solve_box(dz, dy)
    print('primes succeeded:', len(res), 'of', len(PRIMES))
