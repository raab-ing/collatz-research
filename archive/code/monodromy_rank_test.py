# Structural test: is every periodic monodromy M = W + rank-1 ?
# W = composed pure-stencil part; M = full linearized period map.
# If rank(M-W)=1 exactly, the gap-2 resolvent machinery applies universally.
import numpy as np
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 50

def rho_of(coeffs):
    roots = mp.polyroots(coeffs)
    return float(mp.re([x for x in roots
                        if abs(mp.im(x)) < mp.mpf('1e-30') and mp.re(x) < 0][0]))

def rank_test(Y, STEPS, N, label):
    k = np.arange(N)
    def stencil(a, kind):
        if kind == 2:
            out = np.empty(N)
            out[0] = 2 * a[0] + a[1]
            out[1:-1] = 2 * a[1:-1] + a[2:] + a[:-2]
            out[-1] = 2 * a[-1] + a[-2]
            return out
        out = np.empty(N)
        out[:-1] = a[:-1] + a[1:]
        out[-1] = a[-1]
        return out
    def Dval_(a, kind):
        return (2 * a[0] + a[1]) if kind == 2 else (a[0] + a[1])
    Ds = [Dval_(Y[i], STEPS[i]) for i in range(len(STEPS))]
    def period_map(da):
        d = da.copy()
        for i, tk in enumerate(STEPS):
            a, b, D = Y[i], Y[(i + 1) % len(Y)], Ds[i]
            s0, s1 = (2.0, 1.0) if tk == 2 else (1.0, 1.0)
            dD = s0 * d[0] + s1 * d[1]
            d = (stencil(d, tk) - b * dD) / D
        return d
    def pure(da):
        d = da.copy()
        for i, tk in enumerate(STEPS):
            d = stencil(d, tk) / Ds[i]
        return d
    M = np.zeros((N, N)); W = np.zeros((N, N))
    for j in range(N):
        e = np.zeros(N); e[j] = 1.0
        M[:, j] = period_map(e)
        W[:, j] = pure(e)
    sv = np.linalg.svd(M - W, compute_uv=False)
    print(f'{label} N={N}: top singular values of M-W:',
          [f'{x:.2e}' for x in sv[:6]])
    return sv

# ---------- period-4 [T2,T2,T1,T1] ----------
rho4 = rho_of([4, 12, 39, 4])
COEF4 = [
    [(1, 2/9, 1/18), (8/9, 7/36, 1/18), (0, -2/9, -1/18)],
    [(29/27, 4/27, 2/27), (49/36, 2/9, 1/9), (-2/27, -4/27, -2/27)],
    [(23/27, -2/27, 2/27), (17/9, 1/9, 2/9), (4/27, 2/27, -2/27)],
    [(1, 1/2, 0), (5/4, 1/2, 0), (0, -1/2, 0)]]
for N in [40, 80]:
    k = np.arange(N)
    Y4 = []
    for ph in COEF4:
        A, B, C = [a + b * rho4 + c * rho4 * rho4 for a, b, c in ph]
        Y4.append((A + B * k) * 0.5**k + C * rho4**k)
    rank_test(Y4, [2, 2, 1, 1], N, 'period-4 [T2,T2,T1,T1]')

# ---------- period-3 [T2,T2,T1] ----------
rho3 = rho_of([12, 76, 216, 27])
def qv(t):  # t = (num, den) pair list of 3 -> Q(rho) value
    return float(F(t[0][0], t[0][1])) + float(F(t[1][0], t[1][1])) * rho3 \
        + float(F(t[2][0], t[2][1])) * rho3 * rho3
PH3 = [
    [[(628, 625), (96, 625), (112, 5625)], [(116, 125), (56, 375), (8, 375)],
     [(-3, 625), (-96, 625), (-112, 5625)]],
    [[(652, 625), (84, 625), (32, 625)], [(148, 125), (68, 375), (8, 125)],
     [(-27, 625), (-84, 625), (-32, 625)]],
    [[(116, 125), (-28, 125), (-32, 375)], [(34, 25), (-68, 225), (-8, 75)],
     [(9, 125), (28, 125), (32, 375)]]]
for N in [40, 80]:
    k = np.arange(N)
    Y3 = []
    for ph in PH3:
        A, B, C = [qv(c) for c in ph]
        Y3.append((A + B * k) * (2/3)**k + C * rho3**k)
    rank_test(Y3, [2, 2, 1], N, 'period-3 [T2,T2,T1]')

# ---------- period-3 [T2,T1,T1] rational orbit ----------
# y0=(1+k)3^-k, y1=(1+2k)3^-k, y2=(1+4k/3)3^-k ; steps T2,T1,T1
for N in [40, 80]:
    k = np.arange(N)
    Yt = [(1 + k) * (1/3)**k, (1 + 2 * k) * (1/3)**k,
          (1 + 4 * k / 3) * (1/3)**k]
    rank_test(Yt, [2, 1, 1], N, 'period-3 [T2,T1,T1]')
