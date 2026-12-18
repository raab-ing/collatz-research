"""Box nullity scan on modular b_p data — numpy-vectorized RREF.

int64-safe: q ~ 1e6, entries < q, products < q^2 ~ 1e12, sums bounded
by periodic %q.  rows_used = ncols + extra (extra >= ~200 filters
near-misses that break within ~200 orders).
"""
import sys, os
import numpy as np

def load_modq(path):
    B = np.zeros(4096, dtype=np.int64)
    n = 0
    for line in open(path):
        p, v = line.split()
        B[int(p)] = int(v) % int(os.path.basename(path).split('_')[2])
        n = int(p) + 1
    return B[:n]

def series_mul_q(a, b, q, M):
    out = np.zeros(M, dtype=np.int64)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), M - i)
        seg = (a[i:i+1] * b[:lim]) % q
        out[i:i+lim] = (out[i:i+lim] + seg) % q
    return out

def powers_q(B, dy, q):
    M = len(B)
    Bp = [np.zeros(M, dtype=np.int64)]
    Bp[0][0] = 1
    for j in range(1, dy + 1):
        Bp.append(series_mul_q(Bp[-1], B, q, M))
    return Bp

def rref_rank_np(A, ncols, q):
    A = A % q
    nrow = A.shape[0]
    rank = 0
    rr = 0
    for col in range(ncols):
        if rr >= nrow:
            break
        nz = np.nonzero(A[rr:, col] % q)[0]
        if len(nz) == 0:
            continue
        piv = rr + int(nz[0])
        if piv != rr:
            A[[rr, piv]] = A[[piv, rr]]
        inv = pow(int(A[rr, col]) % q, q - 2, q)
        A[rr] = (A[rr] * inv) % q
        factors = A[:, col] % q
        factors[rr] = 0
        mask = factors != 0
        if mask.any():
            A[mask] = (A[mask] - factors[mask, None] * A[rr][None, :]) % q
        rr += 1
        rank += 1
    return rank

def nullity_box(Bp, B, q, dz, dy, nrows):
    Mtot = len(B)
    ncols = (dz + 1) * (dy + 1)
    M = min(Mtot, nrows)
    # build rows as int64 array
    rows = np.zeros((M, ncols), dtype=np.int64)
    for m in range(M):
        imax = min(dz, m)
        for i in range(imax + 1):
            mm = m - i
            base = i
            for j in range(dy + 1):
                rows[m, j * (dz + 1) + i] = Bp[j][mm]
    rank = rref_rank_np(rows, ncols, q)
    return ncols - rank

def main():
    path = sys.argv[1]
    dzmin, dzmax, dymin, dymax = map(int, sys.argv[2:6])
    extra = int(sys.argv[6]) if len(sys.argv) > 6 else 200
    q = int(os.path.basename(path).split('_')[2])
    B = load_modq(path)
    Mtot = len(B)
    print(f'{path}: q={q} terms={Mtot}', flush=True)
    maxdy = dymax
    Bp_cache = {}
    for dy in range(dymin, maxdy + 1):
        if dy not in Bp_cache:
            Bp_cache[dy] = powers_q(B, dy, q)
        row = []
        for dz in range(dzmin, dzmax + 1):
            ncols = (dz + 1) * (dy + 1)
            if ncols > Mtot:
                row.append('  -  ')
                continue
            nu = nullity_box(Bp_cache[dy], B, q, dz, dy, Mtot)
            row.append(f'{nu:3d}' if nu else '  .  ')
            if nu:
                print(f'  HIT dz={dz} dy={dy} nullity={nu}', flush=True)
        print(f'dy={dy:2d}: ' + ' '.join(row), flush=True)

if __name__ == '__main__':
    main()
