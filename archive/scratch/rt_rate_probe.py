"""Second-order pinned LLT probe — measure the RELATIVE remainder rate of
q_L(0,y) = P_0(S_L = y, tau > L)  for y = O(1).

Untwisted q and twisted qt (complex, twist a(V)=exp(-i*theta*3^{-V}) on up-steps).
Also free pinned p_free(L,y) = binom(L,w0) rho^w0 (1-rho)^{L-w0} (exact),
bridge survival B = q/p_free, and the ratio Phi = qt/q.

Outputs at checkpoints t: for target clearances y, the reachable clearance
yhat = j - t*rho nearest y, normalized pinned ratio
    R_t(y) = q_t(0,yhat) * t^{3/2} * sqrt(2 pi sig2) / V_asc(yhat)
which -> const*(1 + c1/sqrt(t) + c2/t + ...).  Fit tells us the rate.
"""
import math, numpy as np, sys, time, json
from numba import njit

RHO = math.log(2.0)/math.log(3.0)
ALPHA = math.log(3.0)/math.log(2.0)
SIG2 = RHO*(1.0-RHO)
THETA = 2.0*math.pi/27.0
VTHRESH = 30.0   # twist ~ 1 for height > 30 (3^-30 ~ 5e-15)

_va = np.load('V_renewal_grid.npy')
_VAX = _va[0]; _VAV = _va[1]
def V_asc(x):
    return float(np.interp(x, _VAX, _VAV))

@njit(cache=True)
def dp_run(Lmax, rho, theta, vthresh, checkpoints):
    nchk = len(checkpoints)
    rows_u = np.zeros((nchk, Lmax+2))
    rows_t = np.zeros((nchk, Lmax+2), dtype=np.complex128)
    dist = np.zeros(Lmax+2); dist[0] = 1.0
    cdist = np.zeros(Lmax+2, dtype=np.complex128); cdist[0] = 1.0+0.0j
    ci = 0
    for t in range(1, Lmax+1):
        nd = np.zeros(Lmax+2)
        ncd = np.zeros(Lmax+2, dtype=np.complex128)
        b = int(math.floor(t*rho)) + 1
        for jp in range(b, t+1):
            s = 0.0
            sc = 0.0+0.0j
            if jp <= t-1:
                s += (1.0-rho)*dist[jp]
                sc += (1.0-rho)*cdist[jp]
            jm = jp-1
            if jm <= t-1:
                v = jm - (t-1)*rho
                if dist[jm] != 0.0:
                    s += rho*dist[jm]
                    if v < vthresh:
                        twr = -theta*(3.0**(-v))
                        cw = complex(math.cos(twr), math.sin(twr))
                        sc += rho*cw*cdist[jm]
                    else:
                        sc += rho*cdist[jm]
                else:
                    # dead predecessor still contributes 0 to both
                    pass
            nd[jp] = s
            ncd[jp] = sc
        dist = nd; cdist = ncd
        if ci < nchk and t == checkpoints[ci]:
            rows_u[ci] = dist
            rows_t[ci] = cdist
            ci += 1
    return rows_u, rows_t

def logC(n,k):
    return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)

def pfree(t, j):
    if j < 0 or j > t: return 0.0
    return math.exp(logC(t,j) + j*math.log(RHO) + (t-j)*math.log(1.0-RHO))

def analyze(rows_u, rows_t, checkpoints, ytargets):
    out = []
    for ci, t in enumerate(checkpoints):
        ru = rows_u[ci]; rt = rows_t[ci]
        for y in ytargets:
            j = int(round(t*RHO + y))
            if j < int(math.floor(t*RHO))+1 or j > t: continue
            yhat = j - t*RHO
            q = ru[j]; qt = rt[j]
            if q <= 0: continue
            Vas = V_asc(yhat)
            R = q * (t**1.5) * math.sqrt(2*math.pi*SIG2) / Vas
            pf = pfree(t, j)
            B = q/pf if pf>0 else float('nan')
            Phi = qt/q
            out.append((t, y, yhat, q, qt.real, qt.imag, R, B*t, B, Phi.real, Phi.imag))
    return out

if __name__ == '__main__':
    Lmax = int(sys.argv[1]) if len(sys.argv)>1 else 16000
    step = int(sys.argv[2]) if len(sys.argv)>2 else 1000
    checkpoints = list(range(step, Lmax+1, step))
    t0=time.time()
    rows_u, rows_t = dp_run(Lmax, RHO, THETA, VTHRESH, checkpoints)
    print(f'DP done Lmax={Lmax} in {time.time()-t0:.1f}s', file=sys.stderr)
    ytargets = [0.3, 0.7, 1.2, 1.8, 2.5, 3.5, 5.0, 8.0]
    res = analyze(rows_u, rows_t, checkpoints, ytargets)
    with open('rt_dp_out.json','w') as f:
        json.dump(res, f)
    for y in ytargets:
        sub = [r for r in res if abs(r[1]-y)<1e-9]
        if not sub: continue
        print(f'--- y={y} ---')
        for r in sub[::max(1,len(sub)//10)]:
            t,y0,yhat,q,qtr,qti,R,Bt,B,Phr,Phi = r
            print(f'  t={t:6d} yhat={yhat:+.3f} R={R:.5f} B*t={Bt:.4f} Phi=({Phr:.4f},{Phi:+.4f}i)')
