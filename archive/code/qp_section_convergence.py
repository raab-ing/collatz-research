# -*- coding: utf-8 -*-
"""qp_section_convergence.py — measure the section-convergence rate of the
quasiperiodic ensemble cocycle (event_cocycle.py).

Periodic analog: defect b_p ~ p^{-5/2}.  Quasiperiodic analog candidate:
the rate at which the cocycle orbit approaches the invariant section
z*(x).  We (A) converge a long orbit and bin the normalized state by phase
to build the section, then (B) run a fresh orbit and measure the
deviation-from-section vs event index, fitting the decay law.
"""
import numpy as np, time, sys
from event_cocycle import event_step, gap_of, ALPHA

K   = int(sys.argv[1]) if len(sys.argv)>1 else 120
NB  = 256                      # phase bins for the section
BURN= int(sys.argv[2]) if len(sys.argv)>2 else 120000   # section-convergence events
MEAS= int(sys.argv[3]) if len(sys.argv)>3 else 60000    # measurement events

def advance(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA, x%1.0   # returns (th_new, x_phase)

def fresh_state():
    C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex)
    C[0]=1.0; Mc[0]=1.0
    return C,Mc

def norm(C,Mc):
    s=C[0] if C[0]!=0 else 1.0
    return C/s, Mc/s

# ---------- PASS A: build section ----------
C,Mc=fresh_state()
th=(1/ALPHA)*0.37
# accumulators per phase bin: sum of normalized profiles + count
sumC=np.zeros((NB,K+1)); sumM=np.zeros((NB,K+1),dtype=complex); cnt=np.zeros(NB)
t0=time.time()
for ev in range(BURN):
    th,x=advance(th)
    g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K)
    C,Mc=norm(C,Mc)
    if ev>=BURN//3:                      # discard early transient
        b=int(x*NB)%NB
        sumC[b]+=C; sumM[b]+=Mc; cnt[b]+=1
print(f'[A] section built: {BURN} events in {time.time()-t0:.0f}s, '
      f'avg/bin={cnt.mean():.0f}, empty bins={int((cnt==0).sum())}')
# section profile per bin (normalized again for safety)
secC=sumC/np.maximum(cnt,1)[:,None]
secM=sumM/np.maximum(cnt,1)[:,None]

def section_at(x):
    b=int(x*NB)%NB
    return secC[b],secM[b]

# ---------- PASS B: measure deviation ----------
C,Mc=fresh_state()
th=(1/ALPHA)*0.731                  # different seed phase
devs=[]; xs=[]; zs=[]
t0=time.time()
for ev in range(MEAS):
    th,x=advance(th)
    g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K)
    C,Mc=norm(C,Mc)
    sC,sM=section_at(x)
    # deviation: L2 over depth of (C-secC) + |Mc-secM|, weighted shallow
    w=np.exp(-np.arange(K+1)/8.0)     # emphasize boundary layer
    dC=np.sqrt(np.sum(w*(C-sC)**2))
    dM=np.sqrt(np.sum(w*np.abs(Mc-sM)**2))
    devs.append(dC+dM)
    xs.append(x); zs.append(Mc[0]/C[0] if C[0]!=0 else 0)
devs=np.array(devs); xs=np.array(xs); zs=np.array(zs)
print(f'[B] measured {MEAS} events in {time.time()-t0:.0f}s')

# fit decay: log dev vs log n (skip first 5% transient, last bit = noise floor)
n=np.arange(1,MEAS+1)
mask=(n>MEAS*0.02)&(n<MEAS*0.98)
ld=np.log(np.maximum(devs[mask],1e-300)); ln=np.log(n[mask])
# robust slope via polyfit on log-log
A=np.vstack([ln,np.ones_like(ln)]).T
slope,icept=np.linalg.lstsq(A,ld,rcond=None)[0]
print(f'dev ~ n^{slope:.4f}   (log-log slope)')
# also exponential fit: log dev vs n
slopeE,iceptE=np.linalg.lstsq(np.vstack([n[mask],np.ones_like(n[mask])]).T,ld,rcond=None)[0]
print(f'dev ~ exp({slopeE:.3e} n)   (semi-log slope, ~0 => algebraic)')
# report dev at checkpoints
for frac in [0.05,0.1,0.2,0.4,0.7,0.95]:
    i=int(MEAS*frac)
    print(f'  n={i:6d}  dev={devs[i]:.4e}  z={zs[i]:+.4f}')
np.save('qp_dev.npy',devs); np.save('qp_xs.npy',xs); np.save('qp_zs.npy',zs)
