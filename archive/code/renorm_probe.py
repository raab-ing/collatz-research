# -*- coding: utf-8 -*-
"""renorm_probe.py — extract event-cocycle fiber operators as matrices, compare
single-event vs CF-return-block products. Self-similarity test."""
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA
RHO=2-ALPHA
K=100
DIM=2*(K+1)  # joint (count,mass-complex-as-real2?) — mass is complex; treat complex arithmetic directly
# build operator matrices column by column: input basis e_j for count, e_j complex for mass
def extract_ops(thstart, gseq):
    """extract the operator product for a sequence of gaps/phases starting at phase thstart.
    Returns matrix B acting on vector [C;M] with complex entries."""
    n=K+1
    Bc=np.zeros((n,n),dtype=complex)  # count output from count input
    Bmc=np.zeros((n,n),dtype=complex) # mass output from count input
    Bm=np.zeros((n,n),dtype=complex)  # mass output from mass input
    # count is autonomous: count output depends only on count input. mass: linear in both? — mass out = R(count-in)+S(mass-in)
    for j in range(n):
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex)
        Cc[j]=1.0
        th=thstart
        for g,thstep in gseq:
            # phase advance happens outside; here apply event with given th,g
            Cc,Mcc=event_step(Cc,Mcc,th,g,K)
            th=thstep
        Bc[:,j]=Cc
        Bmc[:,j]=Mcc
    # mass-input columns (count input zero -> count stays zero)
    for j in range(n):
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex)
        Mcc[j]=1.0+0j
        th=thstart
        for g,thstep in gseq:
            Cc,Mcc=event_step(Cc,Mcc,th,g,K)
            th=thstep
        Bm[:,j]=Mcc
    return Bc,Bmc,Bm

# event sequence from a fixed phase: single events vs return-block products
# advance phases exactly as the orbit does
th=(1/ALPHA)*0.37
# collect next 8 events' (gap, th-at-event, th-after)
seq=[]
thx=th
for i in range(8):
    x=ALPHA*thx;x=(x+RHO)%1.0;thx=x/ALPHA
    g=gap_of(thx)
    seq.append((g,thx))
print('event gaps:', [s[0] for s in seq])
# single event operator for event 0 and event 1
t0=time.time()
Bc0,Bmc0,Bm0=extract_ops(seq[0][1],[seq[0]])
print(f'single extraction {time.time()-t0:.0f}s')
# return-block: composition of events 0+1 (gap pattern depends) — simulate by feeding seq in order
Bc01,Bmc01,Bm01=extract_ops(seq[0][1],[seq[0],seq[1]])
# verify compositionality: B01 should equal B1.B0
Bc1,Bmc1,Bm1=extract_ops(seq[1][1],[seq[1]])
comp_c=Bc1@Bc0
print(f'composition check count: maxdiff {np.abs(comp_c-Bc01).max():.2e}')
comp_m=Bm1@Bm0  # mass-mass block composes multiplicatively if triangular structure
print(f'mass-mass block diag check: Bm0 offdiag structure — nnz ratio {np.mean(np.abs(Bm0)>1e-15):.3f}')
# structural characterization of single-event operator
print()
print('single-event operator structure (Bc0): bandwidth, decay')
nz=np.abs(Bc0)>1e-14
rows,cols=np.where(nz)
print(f'  nnz {nz.sum()}/{Bc0.size}  row range {rows.min()}-{rows.max()} col range {cols.min()}-{cols.max()}')
# super/sub diagonal structure
diag_off=rows-cols
print(f'  diag offset range {diag_off.min()}..{diag_off.max()}')
# column norms — spectral content
cn=np.abs(Bc0).sum(axis=0)
print(f'  column sums first 8: {cn[:8].round(3)}')
print(f'  column sums mid: {cn[40:48].round(3)}')
print(f'  eigenvalue magnitudes top 8: {np.sort(np.abs(np.linalg.eigvals(Bc0)))[::-1][:8].round(4)}')
print(f'  Bm0 eigenvalue magnitudes top 8: {np.sort(np.abs(np.linalg.eigvals(Bm0)))[::-1][:8].round(4)}')
