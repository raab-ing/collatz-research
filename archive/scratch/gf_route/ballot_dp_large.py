"""Large-scale ballot DP: ballotPosWeight(L,w) for L up to MAXL.

Saves rows to npz (object arrays of Python ints -> store as strings? too big).
Instead: keep rows as dicts in memory, extract needed quantities, print.

Boundary: at time t need w_t > t*rho  <=>  w_t >= minw(t)=floor(t*rho)+1.
"""
import math, sys, time
import numpy as np

rho = math.log(2)/math.log(3)
H2 = -rho*math.log2(rho) - (1-rho)*math.log2(1-rho)
mu = 2.0**H2
print(f'rho={rho:.15f}  H2={H2:.15f}  mu=2^H2={mu:.15f}  ln mu={math.log(mu):.15f}')

def minw(t):
    return int(math.floor(t*rho)) + 1

MAXL = int(sys.argv[1]) if len(sys.argv) > 1 else 400

# dp[w] = count; also keep full history of rows for pinned extraction
rows = []
dp = {0: 1}
rows.append(dp)
t0 = time.time()
for t in range(1, MAXL+1):
    mw = minw(t)
    nd = {}
    for w, c in dp.items():
        if w >= mw:
            nd[w] = nd.get(w, 0) + c
        nw = w + 1
        if nw >= mw:
            nd[nw] = nd.get(nw, 0) + c
    dp = nd
    rows.append(dp)
    if t % 100 == 0:
        print(f'  t={t} states={len(dp)} wmax={max(dp)} elapsed={time.time()-t0:.1f}s', flush=True)

# ---- free count B(L) = ballotWordCount(L) ----
print('\n=== free count B(L) = sum_w ballotPosWeight(L,w) ===')
print('L      B(L)              B(L)*L^1.5/mu^L   (should -> const)')
Bs = []
for L in range(0, MAXL+1):
    B = sum(rows[L].values())
    Bs.append(B)
for L in list(range(2, 30)) + [40,60,80,100,150,200,300,400,500,600,700,800,900,1000,MAXL]:
    if L > MAXL: continue
    B = Bs[L]
    val = B * (L**1.5) / (mu**L)
    print(f'{L:4d}  {B:.6e}  {val:.6f}')

# fit B(L) = A mu^L L^{-3/2} (1 + c/L + ...) on tail
Ls = np.array([L for L in range(MAXL//2, MAXL+1) if L >= 20], dtype=float)
Bs_a = np.array([Bs[int(L)] for L in Ls], dtype=float)
y = Bs_a * Ls**1.5 / mu**Ls
# y -> A (1 + c/L ...): fit y = A + cA/L
A_mat = np.vstack([np.ones_like(Ls), 1.0/Ls]).T
coef, *_ = np.linalg.lstsq(A_mat, y, rcond=None)
print(f'\nfit B(L) ~ A mu^L L^-3/2 (1+c/L): A={coef[0]:.6f} c={coef[1]/coef[0]:.4f}')
res = y - A_mat@coef
print(f'  residual std={res.std():.4f} max={np.abs(res).max():.4f} (rel to A: {np.abs(res).max()/coef[0]:.2e})')

np.save('scratch/gf_route/rows_meta.npy', np.array([MAXL]))
# save B values
np.save('scratch/gf_route/Bvals.npy', np.array([Bs[L]/(mu**L) for L in range(MAXL+1)]))
print('saved B/mu^L')
