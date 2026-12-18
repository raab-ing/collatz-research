# -*- coding: utf-8 -*-
"""qp_mass_track.py — directly track ||Mc||, ||Cc||, Mc[0], Cc[0] for converged
orbit A vs mass-perturbed orbit B (counts pinned identical).  Determine whether
the mass recursion genuinely expands relative to counts, or the z-explosion is
a deep-lane ratio artifact.
"""
import numpy as np, sys
from event_cocycle import event_step, gap_of, ALPHA
K=150; BURN=120000; NEV=40000; EPS=1e-8
def adv(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA
def norm(C,Mc):
    s=C[0] if C[0]!=0 else 1.0
    return C/s,Mc/s
# converge A
C=np.zeros(K+1);Mc=np.zeros(K+1,dtype=complex);C[0]=1.0;Mc[0]=1.0
th=(1/ALPHA)*0.37
for ev in range(BURN):
    th=adv(th);g=gap_of(th);C,Mc=norm(*event_step(C,Mc,th,g,K))
sC,sM=C.copy(),Mc.copy()
rng=np.random.default_rng(0)
CB=sC.copy(); MB=sM+EPS*(rng.standard_normal(K+1)+1j*rng.standard_normal(K+1)); CB,MB=norm(CB,MB)
print('ev      |McA|     |McB|     McA[0]    McB[0]    Cc[0]   |McB|/|McA|')
for ev in range(NEV):
    th=adv(th);g=gap_of(th)
    C,Mc=norm(*event_step(C,Mc,th,g,K))
    CB,MB=norm(*event_step(CB,MB,th,g,K))
    if ev%4000==0 or ev==NEV-1:
        nA=np.linalg.norm(Mc); nB=np.linalg.norm(MB)
        print(f'{ev:6d} {nA:.3e} {nB:.3e} {Mc[0]:+.3e} {MB[0]:+.3e} {C[0]:.2e} {nB/max(nA,1e-300):.3e}')
