"""erg_resid_scan.py — resid(v) = logC_v - v*logLam + beta*log v over wide v range.
Uses saved mu/g (s=3 mechanical word, offset-free). Fit exponent beta and
check convergence of resid.
"""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)
RHO = 1.0/ALPHA
MU = 1.9318131065
# precise logLam = alpha*log(mu); mu = 2^{H_2(rho)} -> log mu = H_2(rho) log 2
# H_2(rho) = -rho log2 rho - (1-rho) log2(1-rho); use memo value via MU
LAM = MU**ALPHA
LOGLAM = math.log(LAM)
print(f"ALPHA={ALPHA:.10f} LOGLAM={LOGLAM:.10f} LAM={LAM:.8f}")

m = 400000
mu = np.load(f"mu_sturm_{m}_3.npy")
g = np.load(f"gword_{m}_3.npy")
# a_v = log(g_v + mu_v), v=1..m-1 ; T_n = sum_{v=1}^{n} a_v = logC(n+1)
a = np.zeros(m+1)
for v in range(1, m):
    a[v] = math.log(int(g[v-1]) + mu[v])
T = np.concatenate([[0], np.cumsum(a[1:m])])  # T[n] = sum_{v=1}^n a_v, n=0..m-1
# T[n] = logC(n+1). resid for "m=n+1": logC - m logLam + 1.5 log m
# define resid_n = T[n] - (n+1)*LOGLAM + 1.5*log(n+1)
ns = np.arange(1, m)   # n = 1..m-1 -> m=n+1 = 2..m
resid = T[1:m] - (ns+1)*LOGLAM + 1.5*np.log(ns+1)
# scan resid at log-spaced n
print("\nn, resid(n) [beta=1.5]:")
for n in [100,300,1000,3000,10000,30000,100000,200000,300000,399998]:
    print(f"  n={n}: resid={resid[n-1]:.5f}")
# fit beta locally: resid_beta(n) = T[n] - (n+1)LOGLAM + beta log(n+1)
# choose beta minimizing drift of resid over last decade
for beta in [1.4,1.45,1.5,1.55,1.6]:
    r = T[1:m] - (ns+1)*LOGLAM + beta*np.log(ns+1)
    # look at r at n=100000,200000,399998
    print(f"beta={beta}: r(1e5)={r[99999]:.4f} r(2e5)={r[199999]:.4f} r(4e5)={r[399997]:.4f}")
# global fit: T[n] ~ c1*(n+1) + c2*log(n+1) + c3 over n in [50000,399998]
sel = (ns>=50000)
x1=(ns[sel]+1).astype(float); x2=np.log(ns[sel]+1); y=T[sel]
A=np.vstack([x1,x2,np.ones_like(x1)]).T
coef,res,_,_=np.linalg.lstsq(A,y,rcond=None)
print(f"\nglobal fit T = {coef[0]:.8f}*(n+1) + {coef[1]:.4f}*log(n+1) + {coef[2]:.4f}")
print(f"  c1-LOGLAM={coef[0]-LOGLAM:.3e}  c2={coef[1]:.4f} (expect -1.5)")
# windowed fits of beta
print("\nwindowed beta (fit T = c1 n + c2 log n + c3 on [a,b]):")
for a,b in [(20000,60000),(60000,120000),(120000,200000),(200000,300000),(300000,399998)]:
    sel2=(ns>=a)&(ns<b)
    x1=(ns[sel2]+1).astype(float); x2=np.log(ns[sel2]+1); y=T[sel2]
    A=np.vstack([x1,x2,np.ones_like(x1)]).T
    cf,_,_,_=np.linalg.lstsq(A,y,rcond=None)
    print(f"  [{a},{b}]: c1-LOGLAM={cf[0]-LOGLAM:.3e} c2={cf[1]:.4f} c3={cf[2]:.4f}")
np.save("T_prefix.npy", T)
