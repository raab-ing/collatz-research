# -*- coding: utf-8 -*-
"""qp_contract.py — transverse contraction in PROFILE space (unit-norm mass).
Mass recursion is linear => direction Mc/||Mc|| evolves autonomously.
Track unit profiles pA,pB; projective distance d=min_phase ||pB-e^{i phi}pA||.
Precision-safe (all O(1)).  d->0 rate = transverse contraction = gap analog.
"""
import numpy as np, sys
from event_cocycle import event_step, gap_of, ALPHA
K=int(sys.argv[1]) if len(sys.argv)>1 else 150
BURN=int(sys.argv[2]) if len(sys.argv)>2 else 120000
NEV=int(sys.argv[3]) if len(sys.argv)>3 else 40000
EPS=1e-6
def adv(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA
def pnorm(M):
    n=np.linalg.norm(M); return M/max(n,1e-300)
C=np.zeros(K+1);Mc=np.zeros(K+1,dtype=complex);C[0]=1.0;Mc[0]=1.0
th=(1/ALPHA)*0.37
for ev in range(BURN):
    th=adv(th);g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K); s=C[0];C/=s;Mc/=s
sC,sM=C.copy(),Mc.copy()
rng=np.random.default_rng(0)
CA,MA=sC.copy(),pnorm(sM.copy())
pert=EPS*(rng.standard_normal(K+1)+1j*rng.standard_normal(K+1))
pert=pert-np.vdot(pnorm(sM),pert)/np.vdot(pnorm(sM),pnorm(sM))*pnorm(sM)
CB,MB=sC.copy(),pnorm(sM+pert)
print('ev      proj_dist    overlap')
ds=[];es=[]
for ev in range(NEV):
    th=adv(th);g=gap_of(th)
    CA,MA=event_step(CA,MA,th,g,K); MA=pnorm(MA)
    CB,MB=event_step(CB,MB,th,g,K); MB=pnorm(MB)
    ip=np.vdot(MA,MB)
    d=np.sqrt(max(0.0,2-2*abs(ip)))
    ov=abs(ip)
    ds.append(d);es.append(ev)
    if ev%(NEV//25)==0 or ev==NEV-1:
        print(f'{ev:6d} {d:12.4e} {ov:.8f}')
# fit exponential decay rate in clean regime (last 60%)
ds=np.array(ds);es=np.array(es);m=(es>NEV*0.4)&(ds>0)
if m.sum()>10:
    A=np.vstack([es[m],np.ones(m.sum())]).T
    slope,icept=np.linalg.lstsq(A,np.log(ds[m]),rcond=None)[0]
    print(f'EXPONENTIAL decay rate = {-slope:.3e}/event  (d~exp({slope:.2e} n))')
    # also algebraic check: log d vs log n
    A2=np.vstack([np.log(es[m]),np.ones(m.sum())]).T
    s2,i2=np.linalg.lstsq(A2,np.log(ds[m]),rcond=None)[0]
    print(f'algebraic power-slope = {s2:.3f}   (d~n^{s2:.2f})')
