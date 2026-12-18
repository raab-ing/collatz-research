# Extract GF Puiseux coefficients h_m of G_W(j,1;z)=sum c_p^{(j)} z^p at z=1
# by evaluating at z=1-s^2 for a grid of small s, fitting G(s)=sum h_m s^m.
# c_p known to p=P0 (float64) ; tail p>P0 extrapolated via asymptotic e_k.
import numpy as np
import sys

seq = np.load('p4_cseq.npy')          # (40001,5)
P0 = seq.shape[0] - 1                  # 40000
JMAX = seq.shape[1] - 1

WLO, WHI, NCOR = 20000, 40000, 12
ps = np.arange(WLO, WHI + 1)
E = np.zeros((JMAX + 1, NCOR))
for j in range(JMAX + 1):
    y = seq[ps, j] * ps.astype(float) ** 1.5
    A = np.vstack([ps.astype(float) ** (-k) for k in range(NCOR)]).T
    e, _, _, _ = np.linalg.lstsq(A, y, rcond=None)
    E[j] = e
print('e0..e3 per j:')
for j in range(JMAX + 1):
    print(' j=%d' % j, np.array2string(E[j][:4], precision=8))

P1 = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
# build full c_p arrays (known + extrapolated tail)
CALL = np.zeros((P1 + 1, JMAX + 1))
CALL[:P0 + 1] = seq
pt = np.arange(P0 + 1, P1 + 1, dtype=np.float64)
ptm1_5 = pt ** (-1.5)
for j in range(JMAX + 1):
    s = np.zeros(len(pt))
    for k in range(NCOR):
        s += E[j, k] * pt ** (-k)
    CALL[P0 + 1:, j] = ptm1_5 * s

sgrid = np.array([float(x) for x in sys.argv[2].split(',')]) if len(sys.argv) > 2 else \
    np.array([0.10, 0.08, 0.06, 0.05, 0.04, 0.03, 0.025, 0.02, 0.015, 0.012, 0.01])
DEG = int(sys.argv[3]) if len(sys.argv) > 3 else 8
pidx = np.arange(P1 + 1, dtype=np.float64)
for j in range(JMAX + 1):
    c = CALL[:, j]
    Gs = []
    for s in sgrid:
        z = 1 - s * s
        # sum c_p z^p ; compute z^p via exp(p ln z) in chunks to avoid overflow issues (z<1 fine)
        Gs.append(float(np.dot(c, np.exp(pidx * np.log(z)))))
    Gs = np.array(Gs)
    A = np.vstack([sgrid ** m for m in range(DEG + 1)]).T
    h, _, _, _ = np.linalg.lstsq(A, Gs, rcond=None)
    res = np.max(np.abs(A @ h - Gs))
    print(f'j={j} h[0..{DEG}]={np.array2string(h, precision=6)} res={res:.1e}')
