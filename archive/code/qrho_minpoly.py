"""Minimal polynomial of B(z) for [T2,T2,T1,T1] over Q(rho).

b_p = c0 + c1 rho + c2 rho^2, rho^3 = -1 - (39/4) rho - 3 rho^2
(i.e. 4 rho^3 + 12 rho^2 + 39 rho + 4 = 0).

Method: for primes q where f splits completely mod q (3 roots),
each null-vector coefficient v_k = reduction of a Q(rho)-coefficient
c0+c1 rho+c2 rho^2 at rho=rho_k gives one F_q value.  Three roots
give a Vandermonde system -> recover (c0,c1,c2) mod q per column.
CRT over primes per component, rational reconstruction -> P in Q(rho)[z,y].

Normalization: null-vectors are 1-dim up to scale; fix scale by
requiring v_k[leadcol] = 1 for a chosen column (the presumed monic
leading term).  Verify candidate lead columns by exact check.
"""
import sys, json
from fractions import Fraction as Fr
from find_minpoly_qrho import (load_bp4, triple_to_fq, powers_mod_q,
                               build_rows_q, verify_vec_q, rref_nullvec,
                               nullvec_from_rref, f_eval_mod)
from reconstruct_minpoly import rat_recon

def find_all_roots_mod(q):
    return [x for x in range(q) if f_eval_mod(x, q) == 0]

def vander_solve(rhos, vals, q):
    """Given vals[k] = c0 + c1 rhos[k] + c2 rhos[k]^2 mod q, k=0..2,
    return (c0,c1,c2) mod q.  3x3 solve."""
    # matrix M[k][j] = rhos[k]^j
    M = [[pow(rhos[k], j, q) for j in range(3)] for k in range(3)]
    rhs = vals[:]
    # gaussian elim
    for col in range(3):
        piv = next(r for r in range(col, 3) if M[r][col] % q)
        M[col], M[piv] = M[piv], M[col]
        rhs[col], rhs[piv] = rhs[piv], rhs[col]
        inv = pow(M[col][col] % q, q - 2, q)
        M[col] = [(v * inv) % q for v in M[col]]
        rhs[col] = rhs[col] * inv % q
        for r in range(3):
            if r != col and M[r][col] % q:
                f = M[r][col] % q
                M[r] = [(v - f * w) % q for v, w in zip(M[r], M[col])]
                rhs[r] = (rhs[r] - f * rhs[col]) % q
    return tuple(rhs)

def solve_prime_split(q, rhos, bs, dz, dy, Mtot, leadcol):
    """For one prime with 3 roots, return list over columns of
    (c0,c1,c2) mod q, or None on failure."""
    ncols = (dz + 1) * (dy + 1)
    Msolve = min(Mtot, ncols + 40)
    rowidx = list(range(Msolve))
    vs = []
    for rhoq in rhos:
        B = [triple_to_fq(t, rhoq, q) for t in bs]
        Bp = powers_mod_q(B, dy, q, Mtot)
        rows = build_rows_q(Bp, dz, dy, rowidx)
        pivcols, R = rref_nullvec(rows, ncols, q)
        free = [c for c in range(ncols) if c not in pivcols]
        if len(free) != 1:
            return None
        v = nullvec_from_rref(pivcols, R, ncols, q, free[0])
        # normalize: v[leadcol] -> 1
        lv = v[leadcol] % q
        if lv == 0:
            return None
        inv = pow(lv, q - 2, q)
        v = [(x * inv) % q for x in v]
        # verify against all Mtot orders
        ok, chk = verify_vec_q(Bp, dz, dy, v, q, Mtot)
        if not ok:
            return None
        vs.append(v)
    # per column: vals[k] = vs[k][col] -> vandermonde
    comps = []
    for col in range(ncols):
        vals = [vs[k][col] for k in range(3)]
        comps.append(vander_solve(rhos, vals, q))
    return comps  # list of ncols triples mod q

def crt_combine(residues, moduli):
    """Incremental CRT: residues/moduli are parallel lists (ints).
    Returns (value mod prod(moduli), prod(moduli))."""
    acc, M = residues[0] % moduli[0], moduli[0]
    for r, m in zip(residues[1:], moduli[1:]):
        t = ((r - acc) * pow(M % m, -1, m)) % m
        acc = acc + M * t
        M *= m
    return acc % M, M

def main(dz, dy, path='bp4_exact.txt', leadcol=None, maxprimes=14):
    bs = load_bp4(path)
    Mtot = len(bs)
    ncols = (dz + 1) * (dy + 1)
    # candidate lead columns: prefer last (highest i,j)
    if leadcol is None:
        leadcol = ncols - 1  # (i=dz, j=dy)
    # primes ~1e6 for good CRT height; need f to split completely
    # generate primes
    def isprime(n):
        if n < 2: return False
        for p in range(2, int(n**0.5) + 1):
            if n % p == 0: return False
        return True
    primes = []
    c = 1000003
    while len(primes) < 400:
        if isprime(c):
            primes.append(c)
        c += 2
    print('scanning', len(primes), 'primes for 3-root splits...')
    good = []
    for q in primes:
        rts = find_all_roots_mod(q)
        if len(rts) == 3:
            good.append((q, rts))
            print(f'  q={q}: 3 roots {rts}')
            if len(good) >= maxprimes:
                break
    print('good split primes:', len(good))
    if not good:
        return

    # per-component CRT accumulators
    comp_res = [[[], [], []] for _ in range(ncols)]  # [col][comp] -> list of (residue,modulus)
    used = []
    for q, rhos in good:
        comps = solve_prime_split(q, rhos, bs, dz, dy, Mtot, leadcol)
        if comps is None:
            print(f'  q={q}: nullity/verify fail -- skip')
            continue
        used.append(q)
        for col in range(ncols):
            for comp in range(3):
                comp_res[col][comp].append((comps[col][comp], q))
        print(f'  q={q}: OK ({len(used)} primes total)')

    print('primes used:', used)
    # CRT per column per component
    P = {}
    for col in range(ncols):
        j, i = divmod(col, dz + 1)   # col = j*(dz+1)+i -> y-deg j, z-deg i
        trip = []
        for comp in range(3):
            residues = [r for r, m in comp_res[col][comp]]
            moduli = [m for r, m in comp_res[col][comp]]
            if not residues:
                trip.append(Fr(0)); continue
            val, M = crt_combine(residues, moduli)
            cf = rat_recon(val, M)
            trip.append(cf if cf else Fr(0))
        if any(t != 0 for t in trip):
            P[(i, j)] = tuple(trip)
    print('nonzero coeffs:', len(P))
    json.dump({f'{i},{j}': [str(c.numerator) + '/' + str(c.denominator) for c in trip]
               for (i, j), trip in sorted(P.items())},
              open('P4_qrho.json', 'w'))
    print('saved P4_qrho.json')

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]),
         sys.argv[3] if len(sys.argv) > 3 else 'bp4_exact.txt',
         int(sys.argv[4]) if len(sys.argv) > 4 else None,
         int(sys.argv[5]) if len(sys.argv) > 5 else 14)
