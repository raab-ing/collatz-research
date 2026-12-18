# Fast exact z-series solver for [T2,T1,T1] resolvent via kernel method.
#
# F(x,z) = N/K, K = x^3 - zc(1+x)^4, c=27/256
#   N = x^4 - zc[(6x^2+4x+1)Phi0 + x(4x+1)Phi1 + x^2 Phi2]
#   Phi_j(z) = sum_p phi[j][p] z^p, phi[j][p] = (W^p)_{j,1}
#
# Finite propagation: [z^p]F polynomial in x, deg <= 3p+1.
# At order p>=2 the coefficients of x^{-3},x^{-2},x^{-1} in [z^p]F
# give 3 linear equations determining phi[0..2][p-1]. We extract ONLY
# those coefficients (O(p) work per order, not full convolution).
#
# phi[j][0] = delta_{j1}. All arithmetic exact (Fractions).
from fractions import Fraction as Fr
from math import comb
import sys, time

c = Fr(27, 256)
P = int(sys.argv[1]) if len(sys.argv) > 1 else 60

# Kinv[m][xpower] = coeff of z^m in 1/K = x^{-3} sum_l (zc(1+x)^4/x^3)^l
# coefficient at z^m: x^{-3-3m} c^m (1+x)^{4m}; powers j=0..4m -> x^{-3-3m+j}
# store as dict power->coeff
def kinv_coeff(m):
    d = {}
    base = -3 - 3 * m
    cm = c ** m
    for j in range(4 * m + 1):
        d[base + j] = cm * comb(4 * m, j)
    return d

KINV = [kinv_coeff(m) for m in range(P + 2)]

def Ncoef_at(p, phi):
    """dict x-power -> coeff of z^p in N, given phi[j][q] for q<p."""
    d = {}
    if p == 0:
        d[4] = Fr(1)
        return d
    # -c z * [...] : phi[j][p-1] enters at z^p
    q = p - 1
    for j, terms in ((0, ((2, 6), (1, 4), (0, 1))),
                     (1, ((2, 4), (1, 1))),
                     (2, ((2, 1),))):
        v = phi[j][q]
        if v == 0:
            continue
        for xp, w in terms:
            d[xp] = d.get(xp, Fr(0)) - c * w * v
    return d

def F_neg_coeffs(p, phi, powers=(-3, -2, -1)):
    """coefficients of x^pw in [z^p]F for pw in powers, as affine in u_j=phi[j][p-1]."""
    # [z^p]F = sum_{a+b=p} Ncoef[a] * Kinv[b]
    # Ncoef[a] depends on phi[j][a-1]; Kinv[b] fixed.
    res = {pw: Fr(0) for pw in powers}
    for a in range(p + 1):
        b = p - a
        Nc = Ncoef_at(a, phi)
        if not Nc:
            continue
        Kv = KINV[b]
        for xp, cf1 in Nc.items():
            for pw in powers:
                xq = pw - xp
                cf2 = Kv.get(xq)
                if cf2 is not None:
                    res[pw] += cf1 * cf2
    return res

def solve_order(phi, p):
    """Solve for u_j=phi[j][p-1] from F_neg_coeffs(p)=0 at x^{-3},x^{-2},x^{-1}."""
    # F_neg is affine in u: compute base (u=0) and 3 unit responses.
    # Temporarily treat phi[j][p-1] as unknown: evaluate with u=0 then units.
    saved = [phi[j][p - 1] for j in range(3)]
    for j in range(3):
        phi[j][p - 1] = Fr(0)
    base = F_neg_coeffs(p, phi)
    cols = []
    for j in range(3):
        phi[j][p - 1] = Fr(1)
        Fj = F_neg_coeffs(p, phi)
        cols.append({pw: Fj[pw] - base[pw] for pw in (-3, -2, -1)})
        phi[j][p - 1] = Fr(0)
    for j in range(3):
        phi[j][p - 1] = saved[j]
    # equations: base[pw] + sum_j u_j cols[j][pw] = 0
    M = [[cols[j][pw] for j in range(3)] for pw in (-3, -2, -1)]
    rhs = [-base[pw] for pw in (-3, -2, -1)]
    A = [row[:] + [bb] for row, bb in zip(M, rhs)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [v / pv for v in A[col]]
        for r in range(3):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [v - f * w for v, w in zip(A[r], A[col])]
    return [A[i][3] for i in range(3)]

def F_pos_coeffs(p, phi, jmax=14):
    """coefficients of x^j (j>=0) in [z^p]F — gives phi[j][p] for j>=3."""
    res = {}
    powers = list(range(0, jmax + 1))
    # reuse F_neg machinery but for positive powers
    for a in range(p + 1):
        b = p - a
        Nc = Ncoef_at(a, phi)
        if not Nc:
            continue
        Kv = KINV[b]
        for xp, cf1 in Nc.items():
            for j in powers:
                xq = j - xp
                cf2 = Kv.get(xq)
                if cf2 is not None:
                    res[j] = res.get(j, Fr(0)) + cf1 * cf2
    return res

def main():
    phi = [[Fr(0)] * (P + 1) for _ in range(3)]
    phi[1][0] = Fr(1)
    t0 = time.time()
    for p in range(2, P + 1):
        u = solve_order(phi, p)
        for j in range(3):
            phi[j][p - 1] = u[j]
        if p % 10 == 0:
            print(f'p={p} t={time.time()-t0:.0f}s', flush=True)
    print('phi solved', time.time() - t0)
    # phi[j][p] for j>=3 from positive x-coefficients of [z^p]F
    phiX = {}   # (j,p) -> value for j>=3
    for p in range(P + 1):
        pos = F_pos_coeffs(p, phi)
        for j, v in pos.items():
            if j >= 3 and v != 0:
                phiX[(j, p)] = v
    # b_p = phi[1][p] + (2/3) sum_{j=0}^3 V_j phi[j][p-1]
    V = [Fr(-27, 64), Fr(-81, 128), Fr(-27, 64), Fr(-27, 256)]
    bps = []
    for p in range(1, P):
        b = phi[1][p]
        for j in range(4):
            v = phi[j][p - 1] if j < 3 else phiX.get((j, p - 1), Fr(0))
            b += Fr(2, 3) * V[j] * v
        bps.append(b)
    with open('bp_exact.txt', 'w') as f:
        for i, b in enumerate(bps, 1):
            f.write(f'{i} {b.numerator}/{b.denominator} {float(b):.15e}\n')
    # dump individual phi[j][p] = (W^p)_{j,1} for j=0..7
    with open('phi_exact.txt', 'w') as f:
        for p in range(P + 1):
            row = [str(phi[j][p]) if j < 3 else str(phiX.get((j, p), Fr(0))) for j in range(8)]
            f.write(f'{p} ' + ' '.join(f'{Fr(v).numerator}/{Fr(v).denominator}' for v in row) + '\n')
    print('saved', len(bps), 'exact b_p to bp_exact.txt; phi to phi_exact.txt')
    # amplitude fit on exact tail
    import numpy as np
    bf = np.array([float(b) for b in bps])
    ps = np.arange(1, len(bps) + 1, dtype=float)
    y = bf * ps ** 2.5
    for lo in [10, 20, 30]:
        if lo >= len(bps):
            continue
        m = ps >= lo
        x = 1 / ps[m]
        X = np.vander(x, 5, increasing=True)
        cf, _, _, _ = np.linalg.lstsq(X, y[m], rcond=None)
        print(f'A (p>{lo}): {cf[0]:.12f}')

if __name__ == '__main__':
    main()
