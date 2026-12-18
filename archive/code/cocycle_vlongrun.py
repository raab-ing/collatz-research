# -*- coding: utf-8 -*-
"""vectorized long-run cocycle — K scaling test: does z persist with deep enough truncation?"""
import numpy as np, sys
from event_cocycle import event_step, gap_of, ALPHA
K=int(sys.argv[1]) if len(sys.argv)>1 else 150
nev=int(sys.argv[2]) if len(sys.argv)>2 else 60000
# true-ish seed: concentrated but evolved a few events for a physical profile
Cc=np.zeros(K+1); Mcc=np.zeros(K+1,dtype=complex)
Cc[0]=1.0; Mcc[0]=1.0
th=(1/ALPHA)*0.37
windows={}
import time
t0=time.time()
for ev in range(nev):
    x=ALPHA*th
    x=(x+(2-ALPHA))%1.0
    th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc; Mcc=Mcc/sc
    z=Mcc[0]/Cc[0] if Cc[0]!=0 else 0
    w=ev//10000
    windows.setdefault(w,[]).append((x,z))
print(f'K={K} nev={nev} elapsed {time.time()-t0:.0f}s')
print('z mean per 10k-event window:')
for w in sorted(windows):
    arr=np.array([zz for _,zz in windows[w]])
    print(f'  events {w*10000}-{(w+1)*10000}: Re mean {arr.real.mean():+.5f} std {arr.real.std():.5f} imag mean {arr.imag.mean():+.5f}')
# depth profile at end — how much mass near truncation
prof=np.abs(Mcc)
print()
print('final |mass| depth profile (rel to depth0), selected depths:')
m0=prof[0] if prof[0]>0 else 1
print(' '.join(f'{k}:{prof[k]/m0:.2e}' for k in [0,2,5,10,20,30,50,80,120] if k<=K))
print('count depth profile:')
cp=np.abs(Cc)
print(' '.join(f'{k}:{cp[k]/cp[0]:.2e}' for k in [0,2,5,10,20,30,50,80,120] if k<=K))
