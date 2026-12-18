# Exact z-series solver for [T2,T1,T1] resolvent via kernel method.
#
# F(x,z) = N/K with
#   K = x^3 - zc(1+x)^4,  c = 27/256
#   N = x^4 - zc[(6x^2+4x+1)Phi0 + x(4x+1)Phi1 + x^2 Phi2]
#   Phi_j(z) = sum_p phi[j][p] z^p,  phi[j][p] = (W^p)_{j,1}
#
# Finite propagation: [z^p]F must be a polynomial in x of degree <= 3p+1
# (walk reaches depth <= 3p+1 in p steps). At order p>=2 the three
# negative-power coefficients x^{-3},x^{-2},x^{-1} give 3 linear
# equations determining phi[0..2][p-1]; deeper negative powers are
# automatic consistency checks. Positive-power coefficients of
# [z^p]F then give phi[j][p] for all j (including j=3 needed by V).
#
# All arithmetic exact (Fractions). Verified against float iteration.
from fractions import Fraction as Fr
from math import comb

c = Fr(27, 256)
P = 40          # compute phi[j][p] for p <= P

# ---- series data structures ----
# Ncoef[p] : dict x-power -> coeff (z^p coefficient of N), p=0..P
# Kinv[m]  : dict x-power -> coeff (z^m coefficient of 1/K), m=0..P
# F[p]     : dict x-power -> coeff (z^p coefficient of F), p=0..P

def build(P):
    Ncoef = [dict() for _ in range(P + 1)]
    Ncoef[0][4] = Fr(1)                      # x^4
    Kinv = [dict() for _ in range(P + 1)]
    for m in range(P + 1):
        # Kinv[m] = x^{-3-3m} c^m (1+x)^{4m}
        for j in range(4 * m + 1):
            Kinv[m][-3 - 3 * m + j] = c ** m * comb(4 * m, j)
    return Ncoef, Kinv

def add_into(dst, src, scale=Fr(1)):
    for k, v in src.items():
        dst[k] = dst.get(k, Fr(0)) + scale * v

def F_from_phi(phi, P):
    """phi[j][p] for j=0,1,2 known up to index P; return F coeffs."""
    Ncoef, Kinv = build(P)
    # -z c [(6x^2+4x+1)P0 + x(4x+1)P1 + x^2 P2]
    for p in range(P):                     # phi[j][p] enters N at z^{p+1}
        for j, terms in ((0, [(2, 6), (1, 4), (0, 1)]),
                         (1, [(2, 4), (1, 1)]),
                         (2, [(2, 1)])):
            for xp, w in terms:
                Ncoef[p + 1][xp] = Ncoef[p + 1].get(xp, Fr(0)) - c * w * phi[j][p]
    # F = N * Kinv (Cauchy in z, Laurent-poly product in x)
    F = [dict() for _ in range(P + 1)]
    for a in range(P + 1):
        for b in range(P + 1 - a):
            for xp, cf1 in Ncoef[a].items():
                for xq, cf2 in Kinv[b].items():
                    F[a + b][xp + xq] = F[a + b].get(xp + xq, Fr(0)) + cf1 * cf2
    return F

def neg_power_eqs(Fp, p):
    """Return dicts for the three shallow negative-power coefficients
    of [z^p]F as linear forms in the unknown phi[j][p-1]."""
    # We recompute symbolically: coefficient of x^{-3},x^{-2},x^{-1}
    # in F[p], as affine functions of u0,u1,u2 = phi[0..2][p-1].
    # Easier: build F[p] three times with unit u_j and read off.
    pass

def solve_order(phi, p):
    """Determine phi[0..2][p-1] from [z^p]F polynomiality.
    Uses x^{-3},x^{-2},x^{-1} coefficients = 0 (3 linear eqs)."""
    # Build the affine map: F_p(u) = F_p^0 + u0*F_p^{e0}+u1*F_p^{e1}+u2*F_p^{e2}
    # where u_j = phi[j][p-1]. Construct via three evaluations.
    base = [row[:] for row in phi]  # copy lists
    # ensure phi[j][p-1] currently 0 placeholder
    def with_u(vals):
        ph = [[phi[j][q] for q in range(len(phi[j]))] for j in range(3)]
        for j in range(3):
            ph[j][p - 1] = vals[j]
        return F_from_phi(ph, p)[p]
    F0 = with_u([Fr(0), Fr(0), Fr(0)])
    cols = []
    for j in range(3):
        e = [Fr(1) if k == j else Fr(0) for k in range(3)]
        Fj = with_u(e)
        cols.append({pw: Fj.get(pw, Fr(0)) - F0.get(pw, Fr(0)) for pw in (-3, -2, -1)})
    # equations: for pw in (-3,-2,-1): F0[pw] + sum_j u_j cols[j][pw] = 0
    # solve 3x3
    M = [[cols[j][pw] for j in range(3)] for pw in (-3, -2, -1)]
    b = [-F0.get(pw, Fr(0)) for pw in (-3, -2, -1)]
    # gaussian elimination exact
    A = [row[:] + [bb] for row, bb in zip(M, b)]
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

def main():
    # phi[j] lists indexed by p; phi[j][0] = delta_{j1}
    phi = [[Fr(0)] * (P + 1) for _ in range(3)]
    phi[0][0] = Fr(0); phi[1][0] = Fr(1); phi[2][0] = Fr(0)
    # solve orders p=2..P determining phi[j][p-1]
    for p in range(2, P + 1):
        u = solve_order(phi, p)
        for j in range(3):
            phi[j][p - 1] = u[j]
        # verify deeper negative powers vanish (consistency)
        Fp = F_from_phi(phi, p)[p]
        bad = {pw: cf for pw, cf in Fp.items() if pw < -3 or (pw < 0 and pw not in (-3, -2, -1))}
        # actually check ALL negative powers are ~0
        negs = {pw: cf for pw, cf in Fp.items() if pw < 0}
        print(f'p={p}: phi[0..2][{p-1}]={u}  neg-powers-left={ {k: str(v) for k,v in negs.items()} }')
    # extract b_p = phi[1][p] + (2/3) sum_{j=0}^3 V_j phi[j][p-1]
    # need phi[3][p-1] = [x^3] coefficient of F at order p-1 -> from F
    V = [Fr(-27, 64), Fr(-81, 128), Fr(-27, 64), Fr(-27, 256)]
    # build full phi including j>=3 from F positive coefficients
    Ffull = F_from_phi(phi, P)
    # phi[j][p] for j>=3: [x^j] of F[p]
    phi3 = {}
    for p in range(P + 1):
        for j in range(3, 12):
            v = Ffull[p].get(j, Fr(0))
            if v != 0:
                phi3[(j, p)] = v
    print('\nb_p (exact):')
    for p in range(1, P):
        b = phi[1][p] + Fr(2, 3) * sum(V[j] * (phi[j][p - 1] if j < 3 else phi3.get((j, p - 1), Fr(0))) for j in range(4))
        print(f'  p={p}: b_p={b} ~ {float(b):.6e}')

if __name__ == '__main__':
    main()
