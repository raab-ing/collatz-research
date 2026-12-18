# -*- coding: utf-8 -*-
"""qp_linearized.py — LINEARIZED contraction rate around the invariant section.

Converge orbit A onto the section (long run), snapshot its state; then run
orbit B = snapshot + small perturbation alongside A (same phase sequence).
||A-B|| vs n measures the asymptotic fiber-contraction rate = the spectral
gap analog.  Small perturbation stays in the linear regime -> clean exponent.
"""
import numpy as np, time, sys
from event_cocycle import event_step, gap_of, ALPHA

K    = int(sys.argv[1]) if len(sys.argv)>1 else 120
BURN = int(sys.argv[2]) if len(sys.argv)>2 else 150000
NEV  = int(sys.argv[3]) if len(sys.argv)>3 else 120000
EPS  = float(sys.argv[4]) if len(sys.argv)>4 else 1e-7

def advance(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA

def norm(C,Mc):
    s=C[0] if C[0]!=0 else 1.0
    return C/s, Mc/s

# ---- converge A to section ----
C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex); C[0]=1.0; Mc[0]=1.0
th=(1/ALPHA)*0.37
t0=time.time()
for ev in range(BURN):
    th=advance(th); g=gap_of(th)
    C,Mc=norm(*event_step(C,Mc,th,g,K))
print(f'[burn] {BURN} events {time.time()-t0:.0f}s  z0={Mc[0]/C[0]:+.4f}')
sC,sM=C.copy(),Mc.copy()

# ---- perturbed orbit B alongside continuing A ----
# PHYSICAL perturbation: keep counts Cc on-section (>=0), perturb only the
# complex mass Mc (any complex value is physical).  Gaussian noise on Cc
# would create negative counts = unphysical, leaving the valid cone.
rng=np.random.default_rng(0)
CB=sC.copy()
MB=sM+EPS*(rng.standard_normal(K+1)+1j*rng.standard_normal(K+1))
CB,MB=norm(CB,MB)
w=np.exp(-np.arange(K+1)/10.0)
devs=[]; zs=[]
t0=time.time()
for ev in range(NEV):
    th=advance(th); g=gap_of(th)
    C,Mc=norm(*event_step(C,Mc,th,g,K))       # A continues on section
    CB,MB=norm(*event_step(CB,MB,th,g,K))     # B perturbed
    d=np.sqrt(np.sum(w*(C-CB)**2)+np.sum(w*np.abs(Mc-MB)**2))
    devs.append(d); zs.append(Mc[0]/C[0])
devs=np.array(devs); zs=np.array(zs)
print(f'[meas] {NEV} events {time.time()-t0:.0f}s  init_dev~{EPS:.1e} final={devs[-1]:.3e}')
n=np.arange(1,NEV+1)
mask=(n>NEV*0.02)&(n<NEV*0.95)
ld=np.log(np.maximum(devs[mask],1e-300))
slope,_=np.linalg.lstsq(np.vstack([np.log(n[mask]),np.ones_like(n[mask])]).T,ld,rcond=None)[0]
slopeE,_=np.linalg.lstsq(np.vstack([n[mask],np.ones_like(n[mask])]).T,ld,rcond=None)[0]
print(f'log-log slope = {slope:.4f}  (dev ~ n^{slope:.3f})')
print(f'semi-log slope= {slopeE:.3e} (dev ~ exp({slopeE:.2e} n))')
for a,b in [(0.02,0.1),(0.1,0.3),(0.3,0.55),(0.55,0.8),(0.8,0.95)]:
    i0,i1=int(NEV*a),int(NEV*b)
    nn=np.arange(i0+1,i1+1); dd=np.log(np.maximum(devs[i0:i1],1e-300))
    s,_=np.linalg.lstsq(np.vstack([np.log(nn),np.ones_like(nn)]).T,dd,rcond=None)[0]
    print(f'  n {i0}-{i1}: local slope {s:.4f}')
np.save('qp_lin_dev.npy',devs)
