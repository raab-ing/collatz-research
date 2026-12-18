"""erg_decomp.py — decompose ergodic sum into quasi-periodic Birkhoff part
+ residual drift.  Measure log-m growth of each.

mu_v ~ M(phi_v), phi_v={alpha(v-1)}.  A_qp(v)=log(g_v+M(phi_v)).
sum a_v = sum A_qp + sum [a_v - A_qp].
"""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)
MU = 1.9318131065
LOGLAM = math.log(MU**ALPHA)
m=400000
mu=np.load(f"mu_sturm_{m}_3.npy"); g=np.load(f"gword_{m}_3.npy")
vv=np.arange(1,m+1); muv=mu[1:m+1]
gv=np.array([g[v-1] if v-1<len(g) else 0 for v in vv])
ph=(ALPHA*(vv-1))%1.0

# M(phi): fine binning on asymptotic half
NB=2000
sel=vv>=m//2
edges=np.linspace(0,1,NB+1); ind=np.digitize(ph[sel],edges)-1
M=np.full(NB,np.nan)
for b in range(NB):
    mask=ind==b
    if mask.sum()>3: M[b]=muv[sel][mask].mean()
good=np.isfinite(M)
xs=np.arange(NB)
Mi=np.interp(xs, xs[good], M[good])
# M at all v
idx=np.clip((ph*NB).astype(int),0,NB-1)
Mall=Mi[idx]
Aqp=np.log(gv+Mall)
afull=np.log(gv+muv)
resid_term=afull-Aqp   # ~ (mu-M)/(g+M)

# prefix sums
def pref(x): return np.concatenate([[0],np.cumsum(x)])
PA=pref(Aqp[sel]); PR=pref(resid_term[sel]); PT=pref(afull[sel])
ns=vv[sel]
# fit each prefix sum vs n: P ~ c1 n + c2 log n + c3  over full asymptotic range
for name,P in [('Aqp',PA),('resid',PR),('total',PT)]:
    x1=ns.astype(float); x2=np.log(ns); y=P[1:]
    # use last portion only to avoid transient: v in [m/2,m] already; fit all
    A=np.vstack([x1,x2,np.ones_like(x1)]).T
    cf,_,_,_=np.linalg.lstsq(A,y,rcond=None)
    print(f"{name}: slope_linear={cf[0]:.6f} (vs LOGLAM={LOGLAM:.6f})  logcoef={cf[1]:.4f} const={cf[2]:.4f}")
# Also: mean of Aqp should ~ LOGLAM?
print(f"\nmean Aqp={Aqp[sel].mean():.6f}  mean a={afull[sel].mean():.6f}  LOGLAM={LOGLAM:.6f}")
print(f"mean resid_term={resid_term[sel].mean():.6e}")
# windowed log-coef of resid_term sum: does it give clean log m?
print("\nresid_term prefix sum at checkpoints + log n:")
for n0 in [100000,150000,200000,250000,300000,350000,399999]:
    i=np.searchsorted(ns,n0)
    print(f"  v={ns[i]}: PR={PR[i]:.4f}  PR/ log(v)={PR[i]/math.log(ns[i]):.4f}")
np.save("Aqp.npy",Aqp); np.save("Mall.npy",Mall)
