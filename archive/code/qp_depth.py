# -*- coding: utf-8 -*-
"""qp_depth.py — where does the converged mass |Mc[k]| live vs depth k?
Compare |Mc[k]|, |Cc[k]| profiles and z[k]=Mc[k]/Cc[k] across depth.
If mass piles near K -> truncation artifact; if clean decay -> real section.
Also K-scaling check.
"""
import numpy as np, sys
from event_cocycle import event_step, gap_of, ALPHA
def adv(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA
K=int(sys.argv[1]) if len(sys.argv)>1 else 150
BURN=int(sys.argv[2]) if len(sys.argv)>2 else 120000
C=np.zeros(K+1);Mc=np.zeros(K+1,dtype=complex);C[0]=1.0;Mc[0]=1.0
th=(1/ALPHA)*0.37
for ev in range(BURN):
    th=adv(th);g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K); s=C[0];C/=s;Mc/=s
# sample z[k] profile over many phases, average |z[k]| and |Mc[k]|,|Cc[k]|
NZ=15
accM=np.zeros(NZ);accC=np.zeros(NZ);accZ=np.zeros(NZ);cnt=0
NS=40000
for ev in range(NS):
    th=adv(th);g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K); s=C[0];C/=s;Mc/=s
    for k in range(NZ):
        accM[k]+=abs(Mc[k]);accC[k]+=abs(C[k]);accZ[k]+=abs(Mc[k]/C[k]) if C[k]!=0 else 0
    cnt+=1
accM/=cnt;accC/=cnt;accZ/=cnt
print(f'K={K}: avg |Mc[k]|, |Cc[k]|, |z[k]|=|Mc/Cc| over {NS} events')
print('k      |Mc[k]|      |Cc[k]|      |z[k]|')
for k in range(NZ):
    print(f'{k:3d}  {accM[k]:.3e}  {accC[k]:.3e}  {accZ[k]:.3e}')
# mass centroid
w=accM; cent=np.sum(np.arange(len(w))*w)/max(w.sum(),1e-300)
print(f'mass centroid (first {NZ} depths) = {cent:.2f};  K={K}')
