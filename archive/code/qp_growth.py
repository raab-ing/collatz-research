# -*- coding: utf-8 -*-
"""qp_growth.py — measure count vs mass growth rates of the converged cocycle.

Decoupled recursions: Cc (counts, rotation-independent) and Mc (complex mass,
phase-twisted) evolve independently.  z_k = Mc[k]/Cc[k] bounded iff mass grows
no faster than counts.  Track ||Cc||, ||Mc|| (total + shallow/deep split),
z[0], and the mass/count growth-rate ratio -> is the section stable?
"""
import numpy as np, time, sys
from event_cocycle import event_step, gap_of, ALPHA

K    = int(sys.argv[1]) if len(sys.argv)>1 else 150
NEV  = int(sys.argv[2]) if len(sys.argv)>2 else 120000
SHAL = 15   # shallow-depth cutoff for "observable" mass

def advance(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA

C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex); C[0]=1.0; Mc[0]=1.0
th=(1/ALPHA)*0.37
rows=[]
t0=time.time()
for ev in range(NEV):
    th=advance(th); g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K)
    # NO projective normalization this run -- track RAW growth
    if ev% (NEV//60)==0 or ev==NEV-1:
        nC=np.linalg.norm(C); nM=np.linalg.norm(Mc)
        nMsh=np.linalg.norm(Mc[:SHAL]); nCsh=np.linalg.norm(C[:SHAL])
        z0=Mc[0]/C[0] if C[0]!=0 else np.nan
        # where is the mass concentrated? centroid depth
        w=np.abs(Mc); cent=np.sum(np.arange(K+1)*w)/max(w.sum(),1e-300)
        rows.append((ev,nC,nM,nMsh,nCsh,z0,cent,C[K-1] if K>1 else 0,Mc[K-1] if K>1 else 0))
print(f'K={K} NEV={NEV} {time.time()-t0:.0f}s  (RAW, unnormalized)')
print('ev      |Cc|      |Mc|      |Mc_sh|   |Cc_sh|   z0            mass_centroid  C[K-1]  Mc[K-1]')
for r in rows[::6]:
    print(f'{r[0]:7d} {r[1]:.3e} {r[2]:.3e} {r[3]:.3e} {r[4]:.3e} {r[5]:+.4f}  {r[6]:8.1f}   {r[7]:.1e} {r[8]:.1e}')
# growth rates via log-log on last half
arr=np.array(rows); evs=arr[:,0]
for name,col in [('|Cc|',1),('|Mc|',2),('|Mc_sh|',3),('|Cc_sh|',4)]:
    y=arr[:,col]; m=(evs>NEV*0.4)&(y>0)
    if m.sum()>2:
        s,_=np.linalg.lstsq(np.vstack([np.log(evs[m]),np.ones(m.sum())]).T,np.log(y[m]),rcond=None)[0]
        # exponential rate: log y vs n
        se,_=np.linalg.lstsq(np.vstack([evs[m],np.ones(m.sum())]).T,np.log(y[m]),rcond=None)[0]
        print(f'{name}: power-slope {s:.3f}   exp-rate {se:.3e}/event')
