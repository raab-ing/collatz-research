"""erg_driftsum.py — the drift sum resid_total(m) = sum a_v - sum A_qp(v)
should = -1.5 log m + const + o(1).  Also out-of-sample D_A check."""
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

def build_M(sel_mask, NB=4000):
    edges=np.linspace(0,1,NB+1); ind=np.digitize(ph[sel_mask],edges)-1
    M=np.full(NB,np.nan); mv=muv[sel_mask]
    for b in range(NB):
        mask=ind==b
        if mask.sum()>3: M[b]=mv[mask].mean()
    good=np.isfinite(M)
    Mi=np.interp(np.arange(NB), np.where(good)[0], M[good])
    return Mi,edges

def Mall_of(Mi,NB=4000):
    return Mi[np.clip((ph*NB).astype(int),0,NB-1)]

# --- in-sample M (all v) ---
Mi_all,_=build_M(np.ones(m,dtype=bool))
Mall=Mall_of(Mi_all)
Aqp=np.log(gv+Mall)
afull=np.log(gv+muv)
PA=np.concatenate([[0],np.cumsum(Aqp)])
PT=np.concatenate([[0],np.cumsum(afull)])
RT=PT-PA   # drift sum prefix

# --- out-of-sample: M fit on first half, D_A on second half ---
Mi_h1,_=build_M(vv<=m//2)
Mall_h1=Mall_of(Mi_h1)
Aqp_h1=np.log(gv+Mall_h1)
PA_h1=np.concatenate([[0],np.cumsum(Aqp_h1)])
ns=np.arange(m//2,m)
# orbit mean over second half for Aqp_h1
sl=(ns>=m//2)
ym=PA_h1[ns]
x=ns.astype(float)
cf,_,_,_=np.linalg.lstsq(np.vstack([x,np.ones_like(x)]).T,ym,rcond=None)
meanA_h1=cf[0]
DA_h1=PA_h1[ns]-meanA_h1*ns
print(f"out-of-sample: meanA(second half, M from first)={meanA_h1:.7f} LOGLAM={LOGLAM:.7f}")
print(f"  D_A(second half) range [{DA_h1.min():.3f},{DA_h1.max():.3f}] std={DA_h1.std():.4f}")
cfD,_,_,_=np.linalg.lstsq(np.vstack([np.log(ns),np.ones_like(ns)]).T,DA_h1,rcond=None)
print(f"  D_A ~ {cfD[0]:.4f} log m + {cfD[1]:.3f}")

# --- drift sum RT(m) = PT-PA over full range; fit vs log m ---
print("\ndrift sum RT(m)=sum(a_v-Aqp_v):")
for n in [10000,50000,100000,200000,300000,399999]:
    print(f"  m={n}: RT={RT[n]:.4f}  RT/log(m)={RT[n]/math.log(n):.4f}  RT+1.5log(m)={RT[n]+1.5*math.log(n):.4f}")
ns2=np.arange(50000,m)
RTs=RT[ns2]
cfR,_,_,_=np.linalg.lstsq(np.vstack([np.log(ns2),np.ones_like(ns2)]).T,RTs,rcond=None)
print(f"\nfit RT = {cfR[0]:.4f} log m + {cfR[1]:.4f}  resid_std={np.std(RTs-(cfR[0]*np.log(ns2)+cfR[1])):.4f}")
# windowed RT increments: does each decade add ~-1.5*log(10)?
print("\nRT increments per decade:")
for a,b in [(50000,100000),(100000,200000),(200000,400000)]:
    d=RT[b]-RT[a]
    print(f"  [{a},{b}]: dRT={d:.4f}  -1.5*log(b/a)={-1.5*math.log(b/a):.4f}")
np.save("RT.npy",RT); np.save("PA.npy",PA); np.save("PT.npy",PT)
