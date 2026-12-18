"""Pinned-count profile extraction via float DP normalized by mu^t.

dp[w] ~ ballotPosWeight(t,w)/mu^t  (float64; per-step divide by mu).
At each t, for w0 in window above minw[t], record
    x = w0 - t*rho   (endpoint clearance)
    y = dp[w0] * t^1.5   =  C(t,w0) * t^1.5 / mu^t   ~  G(x)
Also Bnorm[t] = sum_w dp[w] * t^1.5 ~ A (free-count constant).

Saves all (t,x,y) triples to npz for offline analysis.
"""
import math, sys, time
import numpy as np

rho = math.log(2)/math.log(3)
H2 = -rho*math.log2(rho) - (1-rho)*math.log2(1-rho)
mu = 2.0**H2
inv_mu = 1.0/mu

def minw(t):
    return int(math.floor(t*rho)) + 1

MAXL = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
W = int(sys.argv[2]) if len(sys.argv) > 2 else 80     # window above minw
TMIN = int(sys.argv[3]) if len(sys.argv) > 3 else 50  # start recording

dp = {0: 1.0}
recs_t, recs_x, recs_y = [], [], []
Bnorm = np.zeros(MAXL+1)
t0 = time.time()
for t in range(1, MAXL+1):
    mw = minw(t)
    nd = {}
    for w, c in dp.items():
        if w >= mw:
            nd[w] = nd.get(w, 0.0) + c
        nw = w + 1
        if nw >= mw:
            nd[nw] = nd.get(nw, 0.0) + c
    # normalize by mu (true_t/mu^t = (true_{t-1}/mu^{t-1}) contributions /mu)
    for w in nd:
        nd[w] *= inv_mu
    dp = nd
    if t % 200 == 0:
        print(f'  t={t} states={len(dp)} elapsed={time.time()-t0:.1f}s', flush=True)
    if t >= TMIN:
        t15 = t**1.5
        Bnorm[t] = sum(dp.values()) * t15
        lo = mw
        hi = mw + W
        for w0 in range(lo, hi+1):
            c = dp.get(w0)
            if c is not None and c > 0:
                recs_t.append(t); recs_x.append(w0 - t*rho); recs_y.append(c*t15)

np.savez('scratch/gf_route/pinned.npz',
         t=np.array(recs_t), x=np.array(recs_x), y=np.array(recs_y),
         Bnorm=Bnorm, rho=rho, mu=mu, MAXL=MAXL)
print(f'done MAXL={MAXL} records={len(recs_t)} elapsed={time.time()-t0:.1f}s')
print('Bnorm tail:', Bnorm[-10:])
