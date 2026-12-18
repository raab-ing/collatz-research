# -*- coding: utf-8 -*-
"""qp_zconv.py — convergence of the BOUNDARY observable z_k = Mc[k]/Cc[k]
(per-depth mass-per-count, the M-curve analog) under a physical perturbation.

Deep-lane mass transport is a truncation artifact; the meaningful
quasiperiodic observable is the shallow-depth z-profile.  Track
|z_B(k)-z_A(k)| for k=0..KZ vs event index -> the true convergence rate.
"""
import numpy as np, time, sys
from event_cocycle import event_step, gap_of, ALPHA

K    = int(sys.argv[1]) if len(sys.argv)>1 else 150
BURN = int(sys.argv[2]) if len(sys.argv)>2 else 150000
NEV  = int(sys.argv[3]) if len(sys.argv)>3 else 120000
KZ   = 12                     # depths tracked
EPS  = 1e-8

def advance(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA
def norm(C,Mc):
    s=C[0] if C[0]!=0 else 1.0
    return C/s, Mc/s
def zprof(C,Mc):
    # per-depth mass-per-count; guard Cc~0
    out=np.full(KZ,np.nan+0j)
    for k in range(KZ):
        if abs(C[k])>1e-30: out[k]=Mc[k]/C[k]
    return out

# converge A
C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex); C[0]=1.0; Mc[0]=1.0
th=(1/ALPHA)*0.37
for ev in range(BURN):
    th=advance(th); g=gap_of(th); C,Mc=norm(*event_step(C,Mc,th,g,K))
sC,sM=C.copy(),Mc.copy()
rng=np.random.default_rng(0)
CB=sC.copy(); MB=sM+EPS*(rng.standard_normal(K+1)+1j*rng.standard_normal(K+1))
CB,MB=norm(CB,MB)

# record z-deviation per depth over time (log-spaced checkpoints + all for fit)
ND=40; snaps=[]
for ev in range(NEV):
    th=advance(th); g=gap_of(th)
    C,Mc=norm(*event_step(C,Mc,th,g,K))
    CB,MB=norm(*event_step(CB,MB,th,g,K))
    if ev%(NEV//ND)==0 or ev==NEV-1:
        zA=zprof(C,Mc); zB=zprof(CB,MB)
        snaps.append((ev,np.abs(zB-zA)))
print('depth-resolved |zB-zA| at checkpoints (rows=event, cols=depth 0..KZ-1):')
hdr='ev      '+' '.join(f'k={k}' for k in range(KZ))
print(hdr)
for ev,d in snaps:
    print(f'{ev:7d} '+' '.join(f'{d[k]:.1e}' for k in range(KZ)))
# fit boundary-depth (k=0) decay over the measurement
arr=np.array([d for _,d in snaps]); evs=np.array([e for e,_ in snaps])
for k in [0,1,2,3,5,8]:
    y=arr[:,k]; m=np.isfinite(y)&(y>0)
    if m.sum()>3:
        s,_=np.linalg.lstsq(np.vstack([np.log(evs[m]),np.ones(m.sum())]).T,np.log(y[m]),rcond=None)[0]
        print(f'k={k}: log-log slope {s:.3f} (dev~n^{s:.2f})')
np.save('qp_zdev.npy',arr); np.save('qp_zev.npy',evs)
