# Coupled Puiseux solver: s-expansion of the GF entries for [T2,T1,T1].
#
# z = 1 - s^2.  F(x,s) = N/K with
#   K = x^3 - (1-s^2)c(1+x)^4 , c = 27/256
#   N = x^4 - (1-s^2)c[(6x^2+4x+1)Phi0 + x(4x+1)Phi1 + x^2 Phi2]
#   Phi_j(s) = sum_n a[j][n] s^n  = G(j,1; z(s))   (j=0,1,2 unknowns)
# Self-consistency: [x^j]F = Phi_j for j=0,1,2; G(3,1)=[x^3]F.
# B(z) = F_1 + (2z/3) sum_{j=0}^3 V_j F_j  ->  extract [s^3]B = c3.
#
# All coefficients rational if the system is consistent -> c3 rational ->
# amplitude A = c3 * 3/(4 sqrt(pi)) exactly.
from fractions import Fraction as Fr

c = Fr(27, 256)
NS = 14          # s-orders 0..NS
NX = 12          # x-powers 0..NX

def sser_const(v):
    return [Fr(v)] + [Fr(0)] * NS

def smul(a, b):
    """multiply two s-series (lists of Fr) truncated to NS"""
    out = [Fr(0)] * (NS + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if i + j > NS:
                break
            if bj:
                out[i + j] += ai * bj
    return out

def sadd(a, b):
    return [x + y for x, y in zip(a, b)]

def sscale(a, v):
    return [x * v for x in a]

# (1-s^2) as s-series
one_ms2 = [Fr(1)] + [Fr(0), Fr(-1)] + [Fr(0)] * (NS - 2)
zc_ser = smul(one_ms2, sser_const(c))   # z*c as s-series

def build_KN(a):
    """a[j] = s-series for Phi_j (j=0,1,2). Return K,N coefficient lists in x."""
    # K coeffs in x: K_i(s)
    # K = x^3 - zc(1+x)^4 ; zc = (1-s^2)c
    # (1+x)^4 coeffs binomial
    from math import comb
    K = [None] * 5
    for i in range(5):
        K[i] = sscale(zc_ser, -Fr(comb(4, i)))
    K[3] = sadd(K[3], sser_const(Fr(1)))   # + x^3
    # N coeffs in x: N_0..N_4
    # N = x^4 - zc[(6x^2+4x+1)P0 + x(4x+1)P1 + x^2 P2]
    N = [None] * 5
    N[0] = sscale(smul(zc_ser, a[0]), Fr(-1))
    N[1] = sscale(smul(zc_ser, sadd(smul(a[0], sser_const(Fr(4))), a[1])), Fr(-1))
    N[2] = sscale(smul(zc_ser, sadd(sadd(smul(a[0], sser_const(Fr(6))), smul(a[1], sser_const(Fr(4)))), a[2])), Fr(-1))
    N[3] = [Fr(0)] * (NS + 1)
    N[4] = sser_const(Fr(1))
    return K, N

def invert_sser(f):
    """1/f for s-series f with f[0]!=0, truncated NS."""
    out = [Fr(0)] * (NS + 1)
    out[0] = Fr(1) / f[0]
    for n in range(1, NS + 1):
        s = Fr(0)
        for i in range(1, n + 1):
            s += f[i] * out[n - i]
        out[n] = -s / f[0]
    return out

def series_F(a):
    """Return F_k(s) for k=0..NX: coefficients of x^k in F=N/K."""
    K, N = build_KN(a)
    K0inv = invert_sser(K[0])
    # F_k = K0inv * (N_k - sum_{i=1..4} K_i F_{k-i})   (series mult in s)
    F = [None] * (NX + 1)
    for k in range(NX + 1):
        acc = N[k] if k < 5 else [Fr(0)] * (NS + 1)
        for i in range(1, 5):
            if k - i >= 0 and F[k - i] is not None:
                term = smul(K[i], F[k - i])
                acc = [x - y for x, y in zip(acc, term)]
        F[k] = smul(K0inv, acc)
    return F

G0 = Fr(17152, 2187)    # G(0,1;1) exact
G1 = Fr(37888, 6561)    # G(1,1;1)
G2 = Fr(37888, 19683)   # G(2,1;1)

def solve(NITER=NS):
    # a[j][n] unknowns; solve order by order in n.
    # a[j][0] = G(j,1;1) are connection constants (exact rationals above);
    # for n>=1 the system F_j[n]=a[j][n] is nondegenerate.
    a = [[Fr(0)] * (NS + 1) for _ in range(3)]
    a[0][0], a[1][0], a[2][0] = G0, G1, G2

    def F_at_order(n, avec):
        # avec = a[0..2][n]; lower orders already fixed in a
        aa = [row[:] for row in a]
        for j in range(3):
            aa[j][n] = avec[j]
        F = series_F(aa)
        return [F[j][n] for j in range(3)]

    for n in range(1, NITER + 1):
        # solve F_j[n] = a[j][n] for j=0,1,2  (3 eqs, 3 unknowns)
        base = F_at_order(n, [Fr(0)] * 3)
        cols = []
        for j in range(3):
            e = [Fr(1) if k == j else Fr(0) for k in range(3)]
            Fj = F_at_order(n, e)
            cols.append([Fj[k] - base[k] for k in range(3)])
        # equations: base[k] + sum_j u_j cols[j][k] = u_k  (since a[j][n]=u_j)
        # => sum_j (delta_kj - cols[j][k]) u_j = base[k]
        M = [[(Fr(1) if k == j else Fr(0)) - cols[j][k] for j in range(3)] for k in range(3)]
        rhs = base[:]
        # gaussian elim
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
        sol = [A[i][3] for i in range(3)]
        for j in range(3):
            a[j][n] = sol[j]
        if n <= 6 or n % 4 == 0:
            print(f'n={n}: a0={sol[0]} a1={sol[1]} a2={sol[2]}', flush=True)
    return a

def main():
    a = solve()
    # now compute F fully and B(z) s-expansion
    F = series_F(a)
    # B(s) = F_1 + (2(1-s^2)/3) * sum_j V_j F_j,  j=0..3 (F_3=[x^3]F)
    V = [Fr(-27, 64), Fr(-81, 128), Fr(-27, 64), Fr(-27, 256)]
    zser = one_ms2  # z = 1-s^2
    B = F[1][:]
    acc = [Fr(0)] * (NS + 1)
    for j in range(4):
        Fj = F[j] if j < 3 else F[3]
        acc = sadd(acc, sscale(Fj, V[j]))
    B = sadd(F[1], sscale(smul(zser, acc), Fr(2, 3)))
    print('\nB(s) coefficients [s^0..s^6]:')
    for n in range(8):
        print(f'  s^{n}: {B[n]}  ~ {float(B[n]):.8f}')
    c3 = B[3]
    print('\nc3 =', c3, '=', float(c3))
    print('amplitude A = c3*3/(4 sqrt(pi)) =', float(c3) * 3 / (4 * 3.141592653589793 ** 0.5))
    # also individual GF entries for reference
    for j in range(4):
        print(f'G({j},1) s-coefs:', [str(F[j][n]) for n in range(5)])

if __name__ == '__main__':
    main()
