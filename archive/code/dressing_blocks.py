# -*- coding: utf-8 -*-
"""dressing_blocks.py — phase-dressing structure of composed event blocks.
Question: how does the unit-modulus dressing transform under composition?"""
import numpy as np
from event_cocycle import event_step, gap_of, ALPHA
RHO=2-ALPHA
K=60
def extract_dressing(thstart, gseq):
    """returns count skeleton Bc and phase matrix PHI (angle of mass/count ratio)."""
    n=K+1
    Bc=np.zeros((n,n),dtype=complex)
    Bm=np.zeros((n,n),dtype=complex)
    for j in range(n):
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex)
        Cc[j]=1.0
        th=thstart
        for g,thstep in gseq:
            Cc,Mcc=event_step(Cc,Mcc,th,g,K)
            th=thstep
        Bc[:,j]=Cc
        # count-driven mass is zero — need mass-input extraction instead
    for j in range(n):
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex)
        Mcc[j]=1.0+0j
        th=thstart
        for g,thstep in gseq:
            Cc,Mcc=event_step(Cc,Mcc,th,g,K)
            th=thstep
        Bm[:,j]=Mcc
    PHI=np.zeros((n,n))
    with np.errstate(divide='ignore',invalid='ignore'):
        R=np.where(np.abs(Bc)>1e-12,Bm/np.where(np.abs(Bc)>1e-12,Bc,1),0)
        PHI=np.angle(R)
    return Bc,PHI,Bm

th=(1/ALPHA)*0.37
seq=[]
thx=th
for i in range(8):
    x=ALPHA*thx;x=(x+RHO)%1.0;thx=x/ALPHA
    g=gap_of(thx)
    seq.append((g,thx))
print('gap sequence:',[s[0] for s in seq])
# single events
Bc1,PHI1,_=extract_dressing(seq[0][1],[seq[0]])      # gap 2
Bc2,PHI2,_=extract_dressing(seq[1][1],[seq[1]])      # gap 1
# composed block of first two events
BcB,PHIB,_=extract_dressing(seq[0][1],[seq[0],seq[1]])
# count skeleton of composition should be (I+S)^3 — check bandwidth
nz=np.abs(BcB)>1e-12
rows,cols=np.where(nz)
print(f'composed block (2+1): diag-offset range {(rows-cols).min()}..{(rows-cols).max()} — expect 0..3 for (I+S)^3 hmm')
print(f'  top row magnitudes: {np.abs(BcB[0,:6]).round(3)} — expect binomials 1,3,3,1')
# key: diagonal phases per depth compared across single/composed
print()
print('diagonal dressing phases (units pi) by depth:')
print('depth | single g2 | single g1 | composed(2+1)')
for k in range(0,10):
    print(f'  {k}: {PHI1[k,k]/np.pi:+.5f} {PHI2[k,k]/np.pi:+.5f} {PHIB[k,k]/np.pi:+.5f}')
# test additivity: is composed phase = sum of parts?
print()
print('composition algebra test: PHIB - (PHI1+PHI2 transformed?) — raw sum first:')
for k in range(0,8):
    s=(PHI1[k,k]+PHI2[k,k])/np.pi
    print(f'  depth {k}: composed {PHIB[k,k]/np.pi:+.5f} naive-sum {s:+.5f} diff {PHIB[k,k]/np.pi-s:+.5f}')
