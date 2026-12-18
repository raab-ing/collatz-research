# -*- coding: utf-8 -*-
"""long-run cocycle convergence — z-series statistics vs scan."""
import numpy as np
from event_cocycle import event_step, gap_of, ALPHA
K=30
# seed: small-depth concentrated state — initial transient monitored
Cc=np.zeros(K+1); Mcc=np.zeros(K+1,dtype=complex)
Cc[0]=1.0; Mcc[0]=1.0
th=(1/ALPHA)*0.37  # arbitrary initial phase in E
out=[]
windows={}
nev=100000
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
    windows.setdefault(w,[]).append(z)
print('z mean real part per 10k-event window:')
for w in sorted(windows):
    arr=np.array(windows[w])
    print(f'  events {w*10000}-{(w+1)*10000}: Re mean {arr.real.mean():+.5f} std {arr.real.std():.5f} imag mean {arr.imag.mean():+.5f}')
print()
print('scan reference: Re mean -0.39201 std? imag mean -0.21812')
