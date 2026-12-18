# Period-4 [T2,T2,T1,T1] resolvent reduction -- numerical (rho_real).
# Mirrors resolvent_t2t1t1.py: build M (linearized period map) and W
# (composed pure stencil), verify M-W = Y0 V^T rank-1, extract V,
# verify the series identity  (M^p e1)_1 = (W^p)_{1,1} + c*sum V_j (W^{p-1})_{j,1}
# and the B(z) reduction.  Orbit profiles in Q(rho) evaluated at rho_real.
import numpy as np
import mpmath as mp

mp.mp.dps = 50
roots = mp.polyroots([4, 12, 39, 4])
rho = float(mp.re([x for x in roots if abs(mp.im(x)) < mp.mpf('1e-30') and mp.re(x) < 0][0]))
rstar = 0.5
N0 = 300
k = np.arange(N0)

COEF = [
    [(1, 2/9, 1/18), (8/9, 7/36, 1/18), (0, -2/9, -1/18)],
    [(29/27, 4/27, 2/27), (49/36, 2/9, 1/9), (-2/27, -4/27, -2/27)],
    [(23/27, -2/27, 2/27), (17/9, 1/9, 2/9), (4/27, 2/27, -2/27)],
    [(1, 1/2, 0), (5/4, 1/2, 0), (0, -1/2, 0)],
]
def qc(a, b, c):
    return a + b * rho + c * rho * rho
Y = []
for ph in COEF:
    A, B, C = [qc(*t) for t in ph]
    Y.append((A + B * k) * rstar**k + C * rho**k)

def stencil(a, kind):
    if kind == 2:
        out = np.empty(N0)
        out[0] = 2 * a[0] + a[1]
        out[1:-1] = 2 * a[1:-1] + a[2:] + a[:-2]
        out[-1] = 2 * a[-1] + a[-2]
        return out
    out = np.empty(N0)
    out[:-1] = a[:-1] + a[1:]
    out[-1] = a[-1]
    return out

def Dval(a, kind):
    return (2 * a[0] + a[1]) if kind == 2 else (a[0] + a[1])

STEPS = [2, 2, 1, 1]
pairs = [(Y[i], Y[(i + 1) % 4], STEPS[i]) for i in range(4)]
Ds = [Dval(a, tk) for (a, b, tk) in pairs]
print('D_i =', Ds, ' product=', np.prod(Ds))

def pmap_step(a, da, b, kind):
    D = Dval(a, kind)
    s0, s1 = (2.0, 1.0) if kind == 2 else (1.0, 1.0)
    dD = s0 * da[0] + s1 * da[1]
    return (stencil(da, kind) - b * dD) / D

def pmap(da):
    d = da.copy()
    for (a, b, tk) in pairs:
        d = pmap_step(a, d, b, tk)
    return d

def pure(da):
    d = da.copy()
    for (a, b, tk) in pairs:
        d = stencil(d, tk) / Dval(a, tk)
    return d

Mf = np.zeros((N0, N0)); Wf = np.zeros((N0, N0))
for j in range(N0):
    e = np.zeros(N0); e[j] = 1.0
    Mf[:, j] = pmap(e); Wf[:, j] = pure(e)
Rf = Mf - Wf

# rank of Rf via SVD
sv = np.linalg.svd(Rf, compute_uv=False)
print('top singular values of M-W:', sv[:6])

# extract V: left factor should be Y0.  V = Rf^T Y0 / (Y0.Y0) ?
y0v = Y[0]
V = (Rf.T @ y0v) / (y0v @ y0v)
# residual of rank-1 approx Rf ~ y0v V^T  (check orientation)
resid = np.max(np.abs(Rf - np.outer(y0v, V)))
print('rank-1 residual (outer y0,V):', resid)
# alternative: maybe Rf = u V^T with u=Y0 -> V^T = (Y0^T Y0)^{-1} Y0^T Rf
V2 = (y0v @ Rf) / (y0v @ y0v)
resid2 = np.max(np.abs(Rf - np.outer(y0v, V2)))
print('rank-1 residual (outer y0,V2):', resid2)
print('V[:8] =', np.array2string(V[:8], precision=6))
print('V2[:8]=', np.array2string(V2[:8], precision=6))
np.save('p4_V.npy', V2)
np.save('p4_Y0.npy', y0v)
