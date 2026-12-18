"""mc_coho.py — decisive test of mu_v = M(phi_v) + C(phi_v)/v (+D/v^2...).
Per phase bin: least-squares fit mu = M + C*(1/v) [+ D*(1/v^2)] over v in window.
Check: residual size, whether C(phi) bounded/quasi-periodic, whether adding
1/v^2 term is needed.  Also compare fit quality 1/v vs 1/v^2 vs exp.
"""
import numpy as np, math

ALPHA = math.log(3.0)/math.log(2.0)
mu = np.load("mu_sturm_400000_3.npy")
N = len(mu)
v = np.arange(N, dtype=np.float64)
phi = (ALPHA*(v-1.0)) % 1.0

# use v in [v0, N) ; exclude tiny v
v0 = 30000
sel = (v>=v0) & (v<N)
vv = v[sel]; muv = mu[sel]; ph = phi[sel]
NB = 60   # moderate bins for enough points per bin
bidx = np.minimum((ph*NB).astype(int), NB-1)

print("Per-bin fits: model mu = M + C/v  vs  mu = M + C/v + D/v^2")
res1=[];res2=[];Cs=[];Ds=[];Ms=[]
for b in range(NB):
    m = bidx==b
    if m.sum()<50: continue
    x = 1.0/vv[m]; y = muv[m]
    # fit y = M + C x
    A1 = np.vstack([np.ones(m.sum()), x]).T
    c1,_,_,_ = np.linalg.lstsq(A1, y, rcond=None)
    r1 = y - A1@c1
    # fit y = M + C x + D x^2
    A2 = np.vstack([np.ones(m.sum()), x, x*x]).T
    c2,_,_,_ = np.linalg.lstsq(A2, y, rcond=None)
    r2 = y - A2@c2
    res1.append(np.sqrt((r1**2).mean())); res2.append(np.sqrt((r2**2).mean()))
    Ms.append(c1[0]); Cs.append(c1[1]); Ds.append(c2[2])
res1=np.array(res1);res2=np.array(res2);Cs=np.array(Cs);Ds=np.array(Ds);Ms=np.array(Ms)
print(f"  bins={len(res1)}")
print(f"  rms residual 1/v model:   med={np.median(res1):.3e} max={res1.max():.3e}")
print(f"  rms residual 1/v+1/v^2:   med={np.median(res2):.3e} max={res2.max():.3e}")
print(f"  C(phi): range [{Cs.min():.3f},{Cs.max():.3f}] mean={Cs.mean():.3f} std={Cs.std():.3f}")
print(f"  D(phi): range [{Ds.min():.3f},{Ds.max():.3f}] mean={Ds.mean():.3f}")
print(f"  M(phi): range [{Ms.min():.4f},{Ms.max():.4f}]")
# is C(phi) quasi-periodic? sort by bin center and check smoothness/jumps
order=np.argsort(Cs)
print("  sorted C(phi) sample:", np.sort(Cs)[::max(1,len(Cs)//10)])

# Alternative: global fit delta_v = mu_v - M(phi_v) where M from fine binning,
# then check delta_v ~ C(phi_v)/v by regressing delta_v*v on phi.
# First get M(phi) via fine binning over whole range (robust):
NBf=400
late = v>=v0
Mb = np.zeros(NBf); cnt=np.zeros(NBf)
bidxf=np.minimum((phi[late]*NBf).astype(int),NBf-1)
Msum=np.bincount(bidxf,weights=mu[late],minlength=NBf); cc=np.bincount(bidxf,minlength=NBf)
g=cc>0; Mb[g]=Msum[g]/cc[g]
idx=np.where(g)[0]
for b in range(NBf):
    if not g[b]:
        d=np.abs(idx-b); Mb[b]=Mb[idx[d.argmin()]]
delta = mu - Mb[np.minimum((phi*NBf).astype(int),NBf-1)]
# now delta_v for v in [v0,N): fit delta ~ C(phi)/v per fine bin
print("\nFine-bin C(phi)=delta*v check:")
Cv=[]
for b in range(NBf):
    m=(bidxf==b)&(v>=v0)
    if m.sum()<30: continue
    # weighted: delta ~ C/v -> regress delta*v on constant? use median of v*delta
    Cv.append(np.median((v[m]*delta[m])))
Cv=np.array(Cv)
print(f"  C_est=median(v*delta): range [{Cv.min():.3f},{Cv.max():.3f}] mean={Cv.mean():.3f} std={Cv.std():.3f} n={len(Cv)}")
# check if v*delta is stationary in v (1/v form) vs drifting (faster/slower)
# split v range, compare median v*delta
for lo,hi in [(30000,100000),(100000,200000),(200000,300000),(300000,390000)]:
    m=(v>=lo)&(v<hi)
    print(f"   v[{lo},{hi}): med v*delta={np.median(v[m]*delta[m]):.4f}  med|delta|={np.median(np.abs(delta[m])):.3e}")
