# -*- coding: utf-8 -*-
"""qp_twoorbit.py — section-convergence rate via TWO-ORBIT agreement.

No precomputed section (avoids its noise floor): two cocycle orbits from
different seeds, SAME phase sequence theta(n); their state difference -> 0 at
the contraction rate.  This is the clean quasiperiodic analog of defect decay.
"""
import numpy as np, time, sys
from event_cocycle import event_step, gap_of, ALPHA

K   = int(sys.argv[1]) if len(sys.argv)>1 else 120
NEV = int(sys.argv[2]) if len(sys.argv)>2 else 80000

def advance(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA

def norm(C,Mc):
    s=C[0] if C[0]!=0 else 1.0
    return C/s, Mc/s

def seed(kind):
    C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex)
    if kind==0:
        C[0]=1.0; Mc[0]=1.0
    elif kind==1:
        C[0]=0.3; Mc[0]=0.3+0.2j; C[1]=0.7; Mc[1]=-0.1+0.4j; C[2]=0.2; Mc[2]=0.05j
    else:
        C[0]=1.0; Mc[0]=-0.5+0.3j; C[3]=0.4; Mc[3]=0.2-0.1j; C[5]=0.1
    return C,Mc

CA,MA=seed(0); CB,MB=seed(1)
th=(1/ALPHA)*0.37
w=np.exp(-np.arange(K+1)/8.0)
devs=[]; zsA=[]; zsB=[]
t0=time.time()
for ev in range(NEV):
    th=advance(th)
    g=gap_of(th)
    CA,MA=norm(*event_step(CA,MA,th,g,K))
    CB,MB=norm(*event_step(CB,MB,th,g,K))
    dC=np.sqrt(np.sum(w*(CA-CB)**2))
    dM=np.sqrt(np.sum(w*np.abs(MA-MB)**2))
    devs.append(dC+dM)
    zsA.append(MA[0]/CA[0]); zsB.append(MB[0]/CB[0])
devs=np.array(devs); zsA=np.array(zsA); zsB=np.array(zsB)
print(f'K={K} NEV={NEV} elapsed {time.time()-t0:.0f}s')
print(f'final dev={devs[-1]:.3e}  (two-orbit L2 diff)')
n=np.arange(1,NEV+1)
mask=(n>NEV*0.02)&(n<NEV*0.95)
ld=np.log(np.maximum(devs[mask],1e-300)); ln=np.log(n[mask])
slope,icept=np.linalg.lstsq(np.vstack([ln,np.ones_like(ln)]).T,ld,rcond=None)[0]
slopeE,_=np.linalg.lstsq(np.vstack([n[mask],np.ones_like(n[mask])]).T,ld,rcond=None)[0]
print(f'log-log slope (power) = {slope:.4f}   -> dev ~ n^{slope:.3f}')
print(f'semi-log slope (exp)  = {slopeE:.3e}  -> dev ~ exp({slopeE:.2e} n)')
# windowed local slopes to see if exponent is stable or drifting
print('local log-log slopes over windows:')
for a,b in [(0.05,0.2),(0.2,0.4),(0.4,0.6),(0.6,0.8),(0.8,0.95)]:
    i0,i1=int(NEV*a),int(NEV*b)
    nn=np.arange(i0+1,i1+1); dd=np.log(np.maximum(devs[i0:i1],1e-300))
    s,_=np.linalg.lstsq(np.vstack([np.log(nn),np.ones_like(nn)]).T,dd,rcond=None)[0]
    print(f'  n {i0}-{i1}: slope {s:.4f}')
for frac in [0.05,0.2,0.5,0.8,0.95]:
    i=int(NEV*frac); print(f'  n={i:6d} dev={devs[i]:.4e} zA={zsA[i]:+.4f} zB={zsB[i]:+.4f}')
np.save('qp2_dev.npy',devs)
