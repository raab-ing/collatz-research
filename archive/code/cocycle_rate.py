# -*- coding: utf-8 -*-
"""cocycle_rate.py — measure the projective convergence rate of z_k=Mc[k]/Cc[k]
to its quasiperiodic orbit, CLEANLY: run two cocycles, one converged (reference)
one perturbed, measure |z_ref - z_pert| decay vs event count. Also measure
successive-difference increments |z(N)-z(N-dN)| which is what saturation needs."""
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA

def advance(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA
def norm(C,Mc):
    s=C[0] if C[0]!=0 else 1.0
    return C/s, Mc/s

K=40
# reference: long burn-in
C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex); C[0]=1.0; Mc[0]=1.0
th=(1/ALPHA)*0.37
for ev in range(300000):
    th=advance(th); g=gap_of(th); C,Mc=norm(*event_step(C,Mc,th,g,K))
# snapshot reference z at shallow depths over next window, and keep evolving
# measure |z(N)-z(N_prev)| increments at checkpoints for BOTH a fresh and ref
# Simpler: measure autocorrelation-style decay of z increments.
KZ=8
zs=[]
N=120000
prev=None
for ev in range(N):
    th=advance(th); g=gap_of(th); C,Mc=norm(*event_step(C,Mc,th,g,K))
    if ev%2000==0:
        z=np.array([Mc[k]/C[k] if abs(C[k])>1e-30 else np.nan for k in range(KZ)])
        zs.append((ev,z))
zs=np.array([z for _,z in zs])
evs=np.array([e for e,_ in zs]) if False else np.arange(0,N,2000)
# successive differences at lag 1 checkpoint (=2000 events)
print('successive |dz| per depth (checkpoint lag 2000 events):')
for k in range(KZ):
    d=np.abs(np.diff(zs[:,k]))
    d=d[~np.isnan(d)]
    print(f'  k={k}: median {np.median(d):.3e}  last {d[-1]:.3e}')
# fit decay of median |dz| vs checkpoint index for k=0
for k in [0,1,2,3]:
    d=np.abs(np.diff(zs[:,k])); good=~np.isnan(d)
    ee=evs[1:][good]; dd=d[good]
    # local exponent in windows
    exps=[]
    for a in range(0,len(ee)-10,10):
        if a+10<len(ee):
            # slope of log|dz| vs log(ev)
            sl=np.polyfit(np.log(ee[a:a+10]),np.log(dd[a:a+10]+1e-30),1)[0]
            exps.append(-sl)
    print(f'k={k}: local decay exponents {np.round(exps,2)}')
