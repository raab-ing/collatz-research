# -*- coding: utf-8 -*-
"""qp_profile.py — projective convergence of the mass PROFILE on the sphere.
Normalize Mc/||Mc|| each step; track overlap |<pA,pB>|/(|pA||pB|) between
on-section A and mass-perturbed B, plus z[0] for each.
  overlap -> 1.0 : unique attracting profile (section stable)
  overlap -> <1  : distinct profiles (multistable / neutral -> obstruction)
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
CA,MA=sC.copy(),sM.copy()
CB,MB=sC.copy(),sM+EPS*(rng.standard_normal(K+1)+1j*rng.standard_normal(K+1))
def prof(M):
    n=np.linalg.norm(M); return M/max(n,1e-300)
print('ev      overlap(A,B)  |zA0|    arg zA0    |zB0|    arg zB0')
for ev in range(NEV):
    th=adv(th);g=gap_of(th)
    CA,MA=event_step(CA,MA,th,g,K); s=CA[0];CA/=s;MA/=s
    CB,MB=event_step(CB,MB,th,g,K); s=CB[0];CB/=s;MB/=s
    if ev%3000==0 or ev==NEV-1:
        pA=prof(MA); pB=prof(MB)
        ov=abs(np.vdot(pA,pB))
        zA=MA[0]/CA[0]; zB=MB[0]/CB[0]
        print(f'{ev:6d} {ov:11.6f}  {abs(zA):.3e} {np.angle(zA):+.3f}  {abs(zB):.3e} {np.angle(zB):+.3f}')
