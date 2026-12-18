# -*- coding: utf-8 -*-
"""free-run cocycle from TRUE initial profile (raw event-0) — convergence test."""
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA
def mw(n): return int(n/ALPHA)+1
K=150
# build true profile at event n=2 (first event) — small raw run
maxlane=60
C=np.zeros(maxlane);Mre=np.zeros(maxlane);Mim=np.zeros(maxlane)
C[0]=1.0;Mre[0]=1.0
warr=np.arange(maxlane)
profs=[]
for n in range(1,5):
    mn=mw(n)
    nC=np.zeros_like(C);nMre=np.zeros_like(Mre);nMim=np.zeros_like(Mim)
    nC[mn:]+=C[mn:]
    nMre[mn:]+=Mre[mn:]
    nMim[mn:]+=Mim[mn:]
    act=(C!=0);ws=warr[act];sel=(ws+1>=mn)&(ws+1<maxlane);ws=ws[sel]
    if len(ws):
        ex=(n-1)-ALPHA*ws
        incr=np.exp2(np.clip(ex,-1000,1000))
        angle=-2*np.pi*incr/27.0
        ca=np.cos(angle);sa=np.sin(angle)
        fr=Mre[ws];fi=Mim[ws]
        np.add.at(nC,ws+1,C[ws])
        np.add.at(nMre,ws+1,fr*ca-fi*sa)
        np.add.at(nMim,ws+1,fr*sa+fi*ca)
    C,Mre,Mim=nC,nMre,nMim
    if mn-mw(n-1)==1:
        carr=np.array([C[mn+k] if mn+k<maxlane else 0.0 for k in range(K+1)])
        marr=np.array([complex(Mre[mn+k],Mim[mn+k]) if mn+k<maxlane else 0j for k in range(K+1)])
        profs.append((n,(n/ALPHA)%1.0,carr,marr))
n0,th0,c0,m0=profs[0]
print(f'seed at event n={n0}, z={m0[0]/c0[0]:.4f}')
Cc,Mcc=c0.copy(),m0.copy()
s=Cc[0];Cc=Cc/s;Mcc=Mcc/s
th=th0
t0=time.time()
windows={}
nev=300000
for ev in range(nev):
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc;Mcc=Mcc/sc
    z=Mcc[0]/Cc[0] if Cc[0]!=0 else 0
    w=ev//50000
    windows.setdefault(w,[]).append(z)
print(f'{nev} events in {time.time()-t0:.0f}s — Re z mean per 50k window:')
for w in sorted(windows):
    arr=np.array(windows[w])
    print(f'  {w*50000}-{(w+1)*50000}: Re {arr.real.mean():+.5f} imag {arr.imag.mean():+.5f}')
print('scan reference: -0.392 / -0.219')
