"""mc_coho2.py — refined: does mu_v - M(phi_v) - C(phi_v)/v residual decay?
Fit per-bin mu = M + C/v over v in [v0,N).  Then examine residual vs v
(subranges) and whether residual ~ D(phi)/v^2 or quasi-periodic nondecaying.
"""
import numpy as np, math

ALPHA = math.log(3.0)/math.log(2.0)
mu = np.load("mu_sturm_400000_3.npy")
N = len(mu)
v = np.arange(N, dtype=np.float64)
phi = (ALPHA*(v-1.0)) % 1.0
v0=30000
sel = (v>=v0)
vv=v[sel]; muv=mu[sel]; ph=phi[sel]
NB=80
bidx=np.minimum((ph*NB).astype(int),NB-1)

# per-bin fit mu=M+C/v -> get M(phi),C(phi) on bins
Mb=np.zeros(NB);Cb=np.zeros(NB);cnt=np.zeros(NB)
for b in range(NB):
    m=bidx==b
    if m.sum()<50: continue
    x=1.0/vv[m]; y=muv[m]
    A=np.vstack([np.ones(m.sum()),x]).T
    c,_,_,_=np.linalg.lstsq(A,y,rcond=None)
    Mb[b]=c[0];Cb[b]=c[1];cnt[b]=m.sum()
g=cnt>0
# fill empty bins by nearest
idx=np.where(g)[0]
for b in range(NB):
    if not g[b]:
        d=np.abs(idx-b);nb=idx[d.argmin()];Mb[b]=Mb[nb];Cb[b]=Cb[nb]
# residual = mu - M(phi) - C(phi)/v  for ALL v>=v0
phi_all=phi[sel]; v_all=v[sel]; mu_all=mu[sel]
bb=np.minimum((phi_all*NB).astype(int),NB-1)
resid = mu_all - Mb[bb] - Cb[bb]/v_all
print("residual (mu - M - C/v) stats by v-range:")
for lo,hi in [(30000,80000),(80000,150000),(150000,250000),(250000,400000)]:
    m=(v_all>=lo)&(v_all<hi)
    r=resid[m]
    print(f"  v[{lo},{hi}): rms={np.sqrt((r**2).mean()):.3e} med|r|={np.median(np.abs(r)):.3e} max|r|={np.abs(r).max():.3e}")
# does residual decay like 1/v^2? check r*v^2 median
for lo,hi in [(30000,80000),(80000,150000),(150000,250000),(250000,400000)]:
    m=(v_all>=lo)&(v_all<hi)
    print(f"  v[{lo},{hi}): med v^2*|resid|={np.median(v_all[m]**2*np.abs(resid[m])):.3e}  med v*|resid|={np.median(v_all[m]*np.abs(resid[m])):.3e}")
# Also: is resid quasi-periodic in phi (nondecaying)? bin resid by phase, see if stable
NB2=40
b2=np.minimum((phi_all*NB2).astype(int),NB2-1)
print("\nresid mean by phase-bin (v>=250000) — checks quasi-periodic stationarity:")
m=v_all>=250000
for b in range(0,NB2,4):
    mm=(b2==b)&m
    if mm.sum()>0: print(f"  bin{b}: mean resid={resid[mm].mean():+.2e} rms={np.sqrt((resid[mm]**2).mean()):.2e} n={mm.sum()}")
