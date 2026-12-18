# -*- coding: utf-8 -*-
"""qp_raw_growth.py — independent rescaling of count & mass to get TRUE
log-growth rates.  Count & mass recursions are independent (mass carries the
phase twist, |R|=1).  Track log||Cc||, log||McA||, log||McB||.
  lMA-lCc : does mass outgrow count?   lMB-lMA : perturbation growth?
"""
import numpy as np, sys
from event_cocycle import event_step, gap_of, ALPHA
K=150; BURN=120000; NEV=30000; EPS=1e-8
def adv(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA
C=np.zeros(K+1);Mc=np.zeros(K+1,dtype=complex);C[0]=1.0;Mc[0]=1.0
th=(1/ALPHA)*0.37
for ev in range(BURN):
    th=adv(th);g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K); s=C[0];C/=s;Mc/=s
sC,sM=C.copy(),Mc.copy()
rng=np.random.default_rng(0)
CA,MA=sC.copy(),sM.copy()                 # orbit A (on section)
CB,MB=sC.copy(),sM+EPS*(rng.standard_normal(K+1)+1j*rng.standard_normal(K+1))
lCc=lMA=lMB=0.0
print('ev      log|Cc|   log|McA|  log|McB|   McB-McA   McA-Cc')
for ev in range(NEV):
    th=adv(th);g=gap_of(th)
    CA,MA=event_step(CA,MA,th,g,K)         # orbit A pair
    CB,MB=event_step(CB,MB,th,g,K)         # orbit B pair
    nC=np.linalg.norm(CA); CA/=max(nC,1e-300); lCc+=np.log(max(nC,1e-300))
    nA=np.linalg.norm(MA); MA/=max(nA,1e-300); lMA+=np.log(max(nA,1e-300))
    nB=np.linalg.norm(MB); MB/=max(nB,1e-300); lMB+=np.log(max(nB,1e-300))
    nCB=np.linalg.norm(CB); CB/=max(nCB,1e-300)   # B-count == A-count (sanity)
    if ev%3000==0 or ev==NEV-1:
        print(f'{ev:6d} {lCc:9.2f} {lMA:9.2f} {lMB:9.2f} {lMB-lMA:9.3f} {lMA-lCc:9.3f}')
