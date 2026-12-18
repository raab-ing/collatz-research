"""erg_discrep2.py — proper D_A(m): fit orbit mean as slope of PA[m],
then measure sublinear discrepancy growth."""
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
thr=2-ALPHA

NB=4000
edges=np.linspace(0,1,NB+1); ind=np.digitize(ph,edges)-1
M=np.full(NB,np.nan)
for b in range(NB):
    mask=ind==b
    if mask.sum()>3: M[b]=muv[mask].mean()
good=np.isfinite(M)
Mi=np.interp(np.arange(NB), np.where(good)[0], M[good])
Mall=Mi[np.clip((ph*NB).astype(int),0,NB-1)]
Aqp=np.log(gv+Mall)
PA=np.concatenate([[0],np.cumsum(Aqp)])   # PA[m]=sum_{v=1}^m Aqp(v), m=0..399999

# fit slope over [m/2, m-1] (asymptotic)
ns=np.arange(m//2, m)
y=PA[ns]
x=ns.astype(float)
A=np.vstack([x,np.ones_like(x)]).T
cf,_,_,_=np.linalg.lstsq(A,y,rcond=None)
meanA=cf[0]
print(f"orbit mean(A) slope={meanA:.7f}  intercept={cf[1]:.3f}  LOGLAM={LOGLAM:.7f} diff={meanA-LOGLAM:.2e}")
# also slope over last quarter
ns2=np.arange(3*m//4,m); y2=PA[ns2]; x2=ns2.astype(float)
cf2,_,_,_=np.linalg.lstsq(np.vstack([x2,np.ones_like(x2)]).T,y2,rcond=None)
print(f"last-quarter slope={cf2[0]:.7f}")

DA=PA[ns]-meanA*ns
print("\nD_A(m) with fitted mean:")
for n in [100000,150000,200000,250000,300000,350000,399999]:
    i=n-m//2
    print(f"  m={n}: D_A={DA[i]:.4f}  /log={DA[i]/math.log(n):.4f}  /sqrt={DA[i]/math.sqrt(n):.5f}")
# fit DA ~ c log m + d
A3=np.vstack([np.log(ns),np.ones_like(ns)]).T
cf3,_,_,_=np.linalg.lstsq(A3,DA,rcond=None)
print(f"\nfit DA = {cf3[0]:.4f} log m + {cf3[1]:.4f}, resid_std={np.std(DA-(cf3[0]*np.log(ns)+cf3[1])):.4f}")
# windowed max|DA|
for a,b in [(200000,250000),(250000,300000),(300000,350000),(350000,399999)]:
    s=(ns>=a)&(ns<b)
    print(f"  [{a},{b}]: max|DA|={np.abs(DA[s]).max():.4f} std={DA[s].std():.4f}")
