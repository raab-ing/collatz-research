# -*- coding: utf-8 -*-
"""seed-dependence test: cocycle from true initial ensemble vs degenerate seed."""
import numpy as np
from event_cocycle import event_step, gap_of, ALPHA
def mw(n): return int(n/ALPHA)+1
K=30
# build true initial ensemble snapshot at first event after position 40
C={0:1.0}; Mc={0:1.0+0j}
snap=None
thstart=None
for n in range(1,60):
    mnext=mw(n)
    Cn={};Mn={}
    for w in C:
        if w>=mnext:
            Cn[w]=Cn.get(w,0)+C[w]; Mn[w]=Mn.get(w,0)+Mc[w]
        if w+1>=mnext:
            R=np.exp(1j*(-(2*np.pi/27)*2.0**((n-1)-ALPHA*w)))
            Cn[w+1]=Cn.get(w+1,0)+C[w]; Mn[w+1]=Mn.get(w+1,0)+Mc[w]*R
    C,Mc=Cn,Mn
    if n>=40 and mnext-mw(n-1)==1 and snap is None:
        b=mnext
        snap=(np.array([C.get(b+k,0.0) for k in range(K+1)]),
              np.array([Mc.get(b+k,0j) for k in range(K+1)]))
        thstart=(n/ALPHA)%1.0
        print(f'seed snapshot at position {n}, z0={snap[1][0]/snap[0][0]:.4f}')
def run(Cc,Mcc,th,nev,lbl):
    Cc=Cc.astype(float).copy();Mcc=Mcc.astype(complex).copy()
    windows={}
    for ev in range(nev):
        x=ALPHA*th
        x=(x+(2-ALPHA))%1.0
        th=x/ALPHA
        g=gap_of(th)
        Cc,Mcc=event_step(Cc,Mcc,th,g,K)
        sc=Cc[0] if Cc[0]!=0 else 1.0
        Cc=Cc/sc; Mcc=Mcc/sc
        z=Mcc[0]/Cc[0] if Cc[0]!=0 else 0
        w=ev//20000
        windows.setdefault(w,[]).append(z)
    print(f'{lbl}:')
    for w in sorted(windows):
        arr=np.array(windows[w])
        print(f'  events {w*20000}-{(w+1)*20000}: Re mean {arr.real.mean():+.5f} std {arr.real.std():.5f}')
print()
run(snap[0],snap[1],thstart,100000,'TRUE-SEED cocycle z Re mean per 20k events:')
