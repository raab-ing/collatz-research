"""mc_cleanrate.py — clean |mu_v - M(phi_v)| measurement.
M(phi) estimated by fine phase-binning over the LATEST window [lo,N).
delta_v = mu_v - M(phi_v).  Report |delta| percentiles vs v (not just median,
since quasi-periodic C(phi) makes distribution broad).  Also max over phase.
"""
import numpy as np, math

ALPHA = math.log(3.0)/math.log(2.0)
mu = np.load("mu_sturm_400000_3.npy")
N = len(mu)
v = np.arange(N, dtype=np.float64)
phi = (ALPHA*(v-1.0)) % 1.0

def estimate_M(lo, NB):
    m = v>=lo
    bidx=np.minimum((phi[m]*NB).astype(int),NB-1)
    ssum=np.bincount(bidx,weights=mu[m],minlength=NB)
    cnt=np.bincount(bidx,minlength=NB)
    g=cnt>0; Mb=np.zeros(NB); Mb[g]=ssum[g]/cnt[g]
    idx=np.where(g)[0]
    for b in range(NB):
        if not g[b]:
            d=np.abs(idx-b);Mb[b]=Mb[idx[d.argmin()]]
    return Mb

NB=2000
Mb = estimate_M(300000, NB)
bb = np.minimum((phi*NB).astype(int),NB-1)
delta = mu - Mb[bb]

print("v-range      p10|d|    med|d|    p90|d|    max|d|")
for lo in range(20000, 360000, 20000):
    m=(v>=lo)&(v<lo+20000)&(v>0)
    if m.sum()==0: continue
    a=np.abs(delta[m])
    print(f"{lo:7d}-{lo+20000:7d}  {np.percentile(a,10):.2e} {np.median(a):.2e} {np.percentile(a,90):.2e} {a.max():.2e}")

# local log-log slope of median in clean range
meds=[];vc=[]
for lo in range(20000,300000,20000):
    m=(v>=lo)&(v<lo+20000)
    meds.append(np.median(np.abs(delta[m])));vc.append(lo+10000)
meds=np.array(meds);vc=np.array(vc)
for a,b in [(0,6),(0,8),(2,8),(0,10)]:
    if b<=len(meds):
        A=np.polyfit(np.log(vc[a:b]),np.log(meds[a:b]),1)
        print(f"slope[{vc[a]:.0f}..{vc[b-1]:.0f}]={A[0]:.3f}")
# also mean |delta| (captures quasi-periodic amplitude better than median)
print("\nmean|delta| by window:")
for lo in range(20000,360000,40000):
    m=(v>=lo)&(v<lo+40000)
    print(f"  {lo}: mean|d|={np.mean(np.abs(delta[m])):.3e} med={np.median(np.abs(delta[m])):.3e}")
