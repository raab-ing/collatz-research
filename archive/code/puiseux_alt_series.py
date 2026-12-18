"""Full exact Puiseux recursion for [T2,T1,T2,T1].

Ring R = Q(alpha)[r]/(r^2-6), element (P,Q) = P + Q*r, P,Q in Q(alpha).
alpha = root of cub1 (qalpha.py).  r = sqrt(6).

Puiseux: y(s) = alpha + sum_{m>=2} c_m s^m,  u = s^2,  c1 = 0.
F(s,w) = sum_{a,b} A_ab s^{2a} w^b = 0  where w = y - alpha.

Determination (proved):
  k=2: c1 = 0
  k=4: quadratic in c2, disc = 0 -> c2 = -A11/(2 A02) in Q(alpha)
  k=6: c3^2 = -(A12 c2^2 + A03 c2^3 + A21 c2 + A30)/A02  in Q(alpha) [=54675/2048]
  k=7: c4 = -(2 A12 c2 + 3 A03 c2^2 + A21)/(2 A02)       in Q(alpha)
  k>=8: E_k = 2 A02 c3 c_{k-3} + R_k(known) = 0  ->  c_{k-3} = -R_k/(2 A02 c3)
       linear! c_{k-2} coefficient vanishes identically (2 A02 c2 + A11 = 0).

Expected parity: even-index c_{2k} in Q(alpha) (r-part 0),
                  odd-index  c_{2k+1} = r * (Q(alpha) element).
"""
import json, sys
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, '.')
import qalpha as Q
import mpmath as mp
from puiseux_alt_exact2 import loadP, Aab, qfloat

mp.mp.dps = 120

# ---------- ring R = Q(alpha)[r]/(r^2-6) ----------
def rzero(): return (Q.qzero(), Q.qzero())
def rconst(qel): return (qel, Q.qzero())          # Q(alpha) element -> R
def radd(x, y): return (Q.qadd(x[0], y[0]), Q.qadd(x[1], y[1]))
def rsub(x, y): return (Q.qsub(x[0], y[0]), Q.qsub(x[1], y[1]))
def rmul(x, y):
    p1, q1 = x; p2, q2 = y
    return (Q.qadd(Q.qmul(p1, p2), Q.qscale(Q.qmul(q1, q2), Fr(6))),
            Q.qadd(Q.qmul(p1, q2), Q.qmul(p2, q1)))
def rscale(x, v): return (Q.qscale(x[0], v), Q.qscale(x[1], v))
def rinv(x):
    p, q = x
    nrm = Q.qsub(Q.qmul(p, p), Q.qscale(Q.qmul(q, q), Fr(6)))
    ni = Q.qinv(nrm)
    return (Q.qmul(p, ni), Q.qscale(Q.qmul(q, ni), Fr(-1)))
def rdiv(x, y): return rmul(x, rinv(y))
def rfloat(x, rho):
    return qfloat(x[0], rho) + mp.sqrt(6) * qfloat(x[1], rho)

R6 = (Q.qzero(), Q.qconst(Fr(1)) if hasattr(Q, 'qconst') else (Fr(1), Fr(0), Fr(0)))
# c3 = -(135/64) r   (physical branch, A<0)
C3 = (Q.qzero(), Q.qscale((Fr(1), Fr(0), Fr(0)), Fr(-135, 64)))

def w_series(c, K):
    """w(s) = sum_{m=2}^{K} c_m s^m as list of ring elements indexed by power."""
    return c  # c is dict m -> ring element

def series_pow(w, b, kmax):
    """w(s)^b truncated to s^kmax. w: dict m->coeff. Returns dict power->coeff."""
    # start with 1 (empty dict meaning constant 1 at power 0)
    res = {0: rconst((Fr(1), Fr(0), Fr(0)))}
    for _ in range(b):
        new = {}
        for p1, c1 in res.items():
            for m, cm in w.items():
                p = p1 + m
                if p > kmax:
                    continue
                term = rmul(c1, cm)
                new[p] = radd(new.get(p, rzero()), term)
        res = new
    return res

def Ek(k, c, A, kmax=None):
    """[s^k] F(s,w) = sum_{a,b} A_ab [s^{k-2a}] w^b. c: dict m->ring coeff (m>=2)."""
    if kmax is None:
        kmax = k
    total = rzero()
    # group A by b: need w^b for each b present
    bs = sorted({b for (a, b) in A if a * 2 <= k})
    wpows = {}
    for b in bs:
        if b == 0:
            wpows[b] = {0: rconst((Fr(1), Fr(0), Fr(0)))}
        else:
            wpows[b] = series_pow({m: v for m, v in c.items() if m <= kmax}, b, kmax)
    for (a, b), Aab_ in A.items():
        need = k - 2 * a
        if need < 0:
            continue
        coef = wpows.get(b, {}).get(need)
        if coef is None:
            continue
        total = radd(total, rmul(rconst(Aab_), coef))
    return total

def main():
    P = loadP()
    rho = mp.findroot(lambda x: 4096 * x**3 + 1049760 * x**2 + 561201696 * x - 387420489,
                      mp.mpf('0.6894493655959'))
    # build full A table: a<=11 (u deg), b<=9 (y deg); need a+b small for low k
    A = {}
    for a in range(0, 12):
        for b in range(0, 10):
            v = Aab(P, a, b)
            if not Q.qis0(v):
                A[(a, b)] = v
    print('nonzero A_ab:', len(A))

    A02, A11 = A[(0, 2)], A[(1, 1)]
    twoA02 = Q.qscale(A02, Fr(2))
    denom_c3 = rmul(rconst(twoA02), C3)   # 2 A02 c3  (ring element)

    # ---- seed coefficients ----
    c = {}
    c[2] = rconst(Q.qmul(Q.qneg(A11), Q.qinv(Q.qscale(A02, Fr(2)))))
    # c3 given exactly
    c[3] = C3
    # c4 from closed form (verify via E7 recursion too)
    A03, A12, A21 = A[(0, 3)], A[(1, 2)], A[(2, 1)]
    num4 = Q.qadd(Q.qscale(Q.qmul(A12, c[2][0]), Fr(2)),
                  Q.qadd(Q.qscale(Q.qmul(A03, Q.qmul(c[2][0], c[2][0])), Fr(3)), A21))
    c4q = Q.qmul(Q.qneg(num4), Q.qinv(Q.qscale(A02, Fr(2))))
    c[4] = rconst(c4q)

    for m in sorted(c):
        print(f'c{m} = {c[m]}')
        print(f'    float = {mp.nstr(rfloat(c[m], rho), 25)}')

    # ---- recursion k=8..K : solve c_{k-3} from E_k ----
    KMAX = 24
    for k in range(8, KMAX + 3):
        target = k - 3
        if target in c:
            continue
        # E_k with c[target] temporarily absent: compute residual R_k = E_k(c without target)
        # then c_target = -R_k / (2 A02 c3)
        # build w dict excluding target (it isn't in c yet anyway)
        wdict = {m: v for m, v in c.items() if 2 <= m <= k - 2}
        # E_k = sum A_ab [s^{k-2a}] w^b ; compute with current c (target absent => treated 0)
        Rk = Ek(k, wdict, A)
        # subtract nothing: E_k = 2 A02 c3 * c_target + R_k  => c_target = -R_k/denom
        newc = rdiv(rsub(rzero(), Rk), denom_c3)
        c[target] = newc
        parity = 'even' if target % 2 == 0 else 'odd '
        # check purity: even -> r-part ~0 ; odd -> p-part ~0
        ppart, qpart = newc
        print(f'k={k}: c{target} [{parity}] p={Q.qis0(ppart)} q={Q.qis0(qpart)}')
        print(f'    c{target} float = {mp.nstr(rfloat(newc, rho), 25)}')
        # residual check: recompute E_k with new coeff -> should be 0
        wdict2 = {m: v for m, v in c.items() if 2 <= m <= k - 2}
        resid = Ek(k, wdict2, A)
        print(f'    E_{k} residual zero? {Q.qis0(resid[0]) and Q.qis0(resid[1])}')

    # save coefficients
    out = {}
    for m in sorted(c):
        p, q = c[m]
        out[f'c{m}'] = {
            'p': [str(x) for x in p],
            'q': [str(x) for x in q],
            'float': mp.nstr(rfloat(c[m], rho), 30),
        }
    json.dump(out, open('puiseux_alt_series.json', 'w'), indent=1)
    print('\nsaved puiseux_alt_series.json')

if __name__ == '__main__':
    main()
