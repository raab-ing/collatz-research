"""erg_driftform.py — identify the drift form of resid(n)=logC(n)-n*R+1.5log n.
Self-consistent: choose R to remove linear drift, then fit remaining vs loglog n, n^-1/2, etc.
"""
import math
import numpy as np
from erg_mu import compute_g_word

ALPHA=math.log(3)/math.log(2)
m=400000
mu=np.load(f"mu_sturm_{m}_3.npy")
L=int(round(m*ALPHA-0.83))
g=compute_g_word(m,L)
muv=mu[1:m]
h=g[:m-1]+muv
av=np.log(h)
logC=np.cumsum(av)  # logC_partial[k] = sum_{v=1}^{k+1}? check: av index v-1 for step v
# av[i] corresponds to v=i+1, a_v. logC(n)=sum_{v=1}^{n-1}a_v = cumsum index n-2
def lc(n): return logC[n-2] if n>=2 else 0.0
# sample n on log-spaced grid (fine at large n)
ns=np.unique(np.concatenate([
    np.arange(2000,20000,500),
    np.arange(20000,m,20000),
    np.array([m])
]))
ns=ns[(ns>=2)&(ns<=m)]
Y=np.array([lc(int(n)) for n in ns])
nn=ns.astype(float)
# Model: logC = R*n - beta*log n + a + b*loglog n + c*n^-0.5 (try)
# First fit WITHOUT loglog: R, beta, a
for name, extra in [("plain",None),("loglog",'ll'),("loglog+n^-1/2",'llq')]:
    cols=[nn, -np.log(nn), np.ones_like(nn)]
    if extra=='ll': cols.append(np.log(np.log(nn)))
    if extra=='llq': cols += [np.log(np.log(nn)), nn**-0.5]
    A=np.vstack(cols).T
    cf,res,_,_=np.linalg.lstsq(A,Y,rcond=None)
    pred=A@cf; rms=np.std(Y-pred)
    print(f"{name}: R={cf[0]:.7f} beta={cf[1]:.4f} a={cf[2]:.4f}", end="")
    if extra=='ll': print(f" b_loglog={cf[3]:.4f}", end="")
    if extra=='llq': print(f" b_loglog={cf[3]:.4f} c_n^-1/2={cf[4]:.4f}", end="")
    print(f"  rms={rms:.4f}")
# Also: is beta robustly 1.5 when allowing loglog?
# resid using R from plain fit, beta=1.5: resid = logC - R n +1.5log n
A=np.vstack([nn,-np.log(nn),np.ones_like(nn)]).T
cf,_,_,_=np.linalg.lstsq(A,Y,rcond=None)
R=cf[0]
resid=Y - R*nn + 1.5*np.log(nn)
# correlate resid with loglog n and with {alpha n} phase
ph=(ALPHA*nn)%1.0
print(f"\nR_fit={R:.7f} (LOGLAM=1.0436328, diff={R-1.0436328:+.2e})")
# bin resid by phase to see quasi-periodic amplitude at large n
for lo,hi in [(0,.25),(.25,.5),(.5,.75),(.75,1.)]:
    mask=(ph>=lo)&(ph<hi)&(nn>200000)
    if mask.sum(): print(f"  phase[{lo},{hi}): resid mean={resid[mask].mean():.4f} n={mask.sum()}")
# linear drift of resid vs loglog n for n>50000
mask=nn>50000
cf2=np.polyfit(np.log(np.log(nn[mask])),resid[mask],1)
print(f"resid vs loglog n (n>50k): slope={cf2[0]:.4f} intercept={cf2[1]:.4f}")
cf3=np.polyfit(np.log(nn[mask]),resid[mask],1)
print(f"resid vs log n   (n>50k): slope={cf3[0]:.5f} intercept={cf3[1]:.4f}  [slope*log(n) drift]")
