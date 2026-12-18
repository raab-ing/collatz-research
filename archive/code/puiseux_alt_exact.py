# Exact Puiseux recursion for [T2,T1,T2,T1] minimal polynomial.
# G(u,y) = P(1-u,y) has tacnode at (0,alpha).  Branches:
#   y_pm(u) = E(u) +- sqrt(u) O(u),  E,O in Q(alpha)[[u]].
# Equations (exact, from G(u,E+sO)=G(u,E-sO)=0, s^2=u):
#   EVEN: sum_{r>=0} G^{(2r)}(u,E) O^{2r} u^r/(2r)!   = 0
#   ODD : sum_{r>=0} G^{(2r+1)}(u,E) O^{2r+1} u^r/(2r+1)! = 0
# where G^{(t)} = d^t G/dy^t at (u,E).  Triangular recursion in u.
# All arithmetic in Q(alpha) triples (qalpha.py).
import json, sys
from fractions import Fraction as Fr
from math import comb, factorial
sys.path.insert(0, '.')
from qalpha import qadd, qsub, qneg, qscale, qmul, qinv, qis0, qzero, ALPHA

P = {}
for k, v in json.load(open('P4alt_exact.json')).items():
    i, j = map(int, k.split(','))
    n, d = v.split('/')
    P[(i, j)] = Fr(int(n), int(d))

# ---- truncated u-series over Q(alpha): list of triples, index = u-power ----
KMAX = 12

def s_add(a, b):
    n = max(len(a), len(b))
    return [qadd(a[i] if i < len(a) else qzero(),
                b[i] if i < len(b) else qzero()) for i in range(n)]

def s_scale(a, v):  # v: Q(alpha) triple
    return [qmul(x, v) for x in a]

def s_mul(a, b):
    out = [qzero()] * (KMAX + 1)
    for i, ai in enumerate(a):
        if i > KMAX or qis0(ai):
            continue
        for j, bj in enumerate(b):
            if i + j > KMAX or qis0(bj):
                break
            out[i + j] = qadd(out[i + j], qmul(ai, bj))
    return out

def s_const(v):
    return [v] + [qzero()] * KMAX

def s_pow(base, n):
    # base^n truncated (base is u-series with zero constant allowed only if n small)
    out = s_const((Fr(1), Fr(0), Fr(0)))
    for _ in range(n):
        out = s_mul(out, base)
    return out

# G(u,y) = sum p_ij (1-u)^i y^j ; as polynomial in y with u-series coeffs.
# Build G_y derivatives: dG/dy = sum p_ij (1-u)^i j y^{j-1}
# Represent G^{(t)}(u,E) via Taylor: G(u,E+dw) coefficients.
# Simpler: precompute polynomial G(u,y) coeffs in y as u-series.

def binom_u(i, a):
    # [u^a](1-u)^i = (-1)^a C(i,a)
    return Fr((-1) ** a * comb(i, a))

# Gy[t] = list over y-degree d of u-series coeff of y^d in G^{(t)}(u,y)
# G^{(t)}(u,y) = sum_{i,j} p_ij (1-u)^i * j!/(j-t)! * y^{j-t}  (j>=t)
def build_derivatives(t):
    # returns dict ydeg -> u-series (list of Q(alpha) triples), coeff of y^ydeg
    res = {}
    for (i, j), pij in P.items():
        if j < t:
            continue
        fall = 1
        for r in range(t):
            fall *= (j - r)
        yd = j - t
        # u-series for (1-u)^i * pij * fall
        use = [qzero()] * (KMAX + 1)
        for a in range(min(i, KMAX) + 1):
            use[a] = qscale((Fr(1), Fr(0), Fr(0)), pij * fall * binom_u(i, a))
        cur = res.get(yd)
        res[yd] = s_add(cur, use) if cur else use
    return res

DER = {t: build_derivatives(t) for t in range(0, 10)}

def eval_at_uE(t, E):
    # G^{(t)}(u,E(u)) as u-series: sum_yd coeff_yd(u) * E(u)^yd
    res = [qzero()] * (KMAX + 1)
    for yd, use in DER[t].items():
        res = s_add(res, s_mul(use, s_pow(E, yd)))
    return res

def solve_order(m, E, O):
    """Return (e_m, o_m) solving u^m coefficients of EVEN/ODD eqs.
    E,O are lists of triples (known coeffs up to m-1)."""
    # Build E,O extended with unknowns? Instead: equations are polynomial in
    # e_m,o_m. We solve by expanding with symbolic placeholders is heavy;
    # use the fact that at order m the equations are low-degree in e_m,o_m.
    # Strategy: numeric-free exact solve via trying the linear structure.
    pass

if __name__ == '__main__':
    # sanity: evaluate G(u,E) even/odd eq residuals with E=e0 const, O=0
    E0 = [ALPHA] + [qzero()] * KMAX
    O0 = [qzero()] * (KMAX + 1)
    # check G(0,alpha)=0: eval G^{(0)}(u=0 part) -- coefficient u^0 of eval_at_uE(0,E0)
    g0 = eval_at_uE(0, E0)
    print('G(u,E0) u^0 coeff:', g0[0], '(should be 0)')
    print('float:', end=' ')
    import mpmath as mp
    rho = mp.findroot(lambda x: 4096 * x**3 + 1049760 * x**2 + 561201696 * x - 387420489, mp.mpf('0.7'))
    def fq(a):
        return mp.nstr(mp.mpf(a[0].numerator) / a[0].denominator + rho * mp.mpf(a[1].numerator) / a[1].denominator + rho ** 2 * mp.mpf(a[2].numerator) / a[2].denominator, 8)
    print(fq(g0[0]))
