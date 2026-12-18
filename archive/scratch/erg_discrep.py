"""erg_discrep.py — measure Birkhoff discrepancy D_A(m) of the quasi-periodic
observable A(phi)=log(g(phi)+M(phi)) on the circle, phi={alpha(v-1)}.

D_A(m) = sum_{v<=m} A(phi_v) - m * ∫A.  Growth: O(1)? O(log m)? O(sqrt m)?
This decides whether -1.5 log m comes from drift or discrepancy.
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

# --- letter function g(phi): determine threshold empirically ---
# g_v=2 iff ? in terms of phi={alpha(v-1)}.  g_v=floor(av)-floor(a(v-1)).
# {a(v-1)}=phi.  a(v-1)=k+phi.  a(v)=a(v-1)+a = k+phi+alpha.
# floor(av)=k+floor(phi+alpha). floor(a(v-1))=k.  g_v=floor(phi+alpha).
# phi in [0,1): floor(phi+alpha)=1 if phi<2-alpha=0.41504 else 2? alpha=1.585
# phi+alpha in [alpha,alpha+1)=[1.585,2.585): floor=1 if phi<0.415 else 2.
# BUT g_v in {1,2}: floor(phi+alpha) gives 1 or 2.  check: phi=0 -> floor(1.585)=1 ->g=1?
# verify numerically below.
thr = 2-ALPHA   # 0.415037...
gphi = np.where(ph < thr, 1, 2)   # guess: phi<thr -> g=1
# verify against actual gv
match = (gphi==gv).mean()
print(f"letter-fn match={match:.5f}  thr={thr:.6f}")
# find mismatches pattern
mis = np.where(gphi!=gv)[0]
print(f"mismatches: {len(mis)} first at v={vv[mis[:5]] if len(mis) else '-'}")
# maybe threshold is different; check phi values at g=1 vs g=2 boundary
p1=ph[gv==1]; p2=ph[gv==2]
print(f"phi range g=1: [{p1.min():.4f},{p1.max():.4f}]  g=2: [{p2.min():.4f},{p2.max():.4f}]")

# --- M(phi): fine binning on FULL range (v-independent stationary mean) ---
NB=4000
edges=np.linspace(0,1,NB+1); ind=np.digitize(ph,edges)-1
M=np.full(NB,np.nan)
for b in range(NB):
    mask=ind==b
    if mask.sum()>3: M[b]=muv[mask].mean()
good=np.isfinite(M)
Mi=np.interp(np.arange(NB), np.where(good)[0], M[good])

# A(phi) on fine grid for circle integral: use bin centers
phi_c=(edges[:-1]+edges[1:])/2
# g at bin center via letter rule (use gphi rule consistently)
g_c=np.where(phi_c<thr,1,2)
A_c=np.log(g_c+Mi)
meanA=np.trapezoid(A_c, phi_c)  # ~ integral
print(f"\nmean A (circle integral) = {meanA:.6f}   LOGLAM={LOGLAM:.6f}  diff={meanA-LOGLAM:.2e}")
# empirical mean of A_qp(v)=log(g_v+M(phi_v))
Mall=Mi[np.clip((ph*NB).astype(int),0,NB-1)]
Aqp=np.log(gv+Mall)
print(f"empirical mean Aqp = {Aqp.mean():.6f}")

# --- D_A(m): prefix sum of Aqp minus m*meanA ---
PA=np.concatenate([[0],np.cumsum(Aqp)])
# D_A at checkpoints
print("\nD_A(m) = sum Aqp - m*meanA :")
for n in [1000,5000,10000,50000,100000,200000,300000,399999]:
    print(f"  m={n}: D_A={PA[n]-n*meanA:.4f}   /log(m)={(PA[n]-n*meanA)/math.log(n):.4f}")
# also vs sqrt(m), m^0.4 etc
print("\nfit D_A ~ c log m + d over [1e4,4e5]:")
ns=np.arange(10000,m)
DA=PA[ns]-ns*meanA
A=np.vstack([np.log(ns),np.ones_like(ns)]).T
cf,_,_,_=np.linalg.lstsq(A,DA,rcond=None)
print(f"  c={cf[0]:.4f} d={cf[1]:.4f}  resid_std={np.std(DA-(cf[0]*np.log(ns)+cf[1])):.4f}")
# bounded? print max |D_A| in windows
for a,b in [(10000,50000),(50000,100000),(100000,200000),(200000,300000),(300000,399999)]:
    s=(ns>=a)&(ns<b)
    print(f"  [{a},{b}]: max|D_A|={np.abs(DA[s]).max():.4f} mean={DA[s].mean():.4f}")
