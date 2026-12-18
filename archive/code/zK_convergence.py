# -*- coding: utf-8 -*-
"""zK_convergence.py — do truncated invariant sections z_K converge to scan truth?
Free-run cocycle at several K, compare asymptotic window means."""
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA
def mw(n): return int(n/ALPHA)+1
# true seed profile at first event (same construction as before)
maxlane=60
C=np.zeros(maxlane);Mre=np.zeros(maxlane);Mim=np.zeros(maxlane)
C[0]=1.0;Mre[0]=1.0
warr=np.arange(maxlane)
Kmax=600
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
        carr=np.array([C[mn+k] if mn+k<maxlane else 0.0 for k in range(Kmax+1)])
        marr=np.array([complex(Mre[mn+k],Mim[mn+k]) if mn+k<maxlane else 0j for k in range(Kmax+1)])
        profs.append((n,(n/ALPHA)%1.0,carr,marr))
n0,th0,c0,m0=profs[0]
nev=200000
results={}
for K in (150,300,600):
    Cc,Mcc=c0[:K+1].copy(),m0[:K+1].copy()
    th=th0
    t0=time.time()
    tail=[]
    for ev in range(nev):
        x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
        g=gap_of(th)
        Cc,Mcc=event_step(Cc,Mcc,th,g,K)
        sc=Cc[0] if Cc[0]!=0 else 1.0
        Cc=Cc/sc;Mcc=Mcc/sc
        if ev>=nev-20000:
            tail.append(Mcc[0]/Cc[0] if Cc[0]!=0 else 0)
    arr=np.array(tail)
    results[K]=(arr.real.mean(),arr.imag.mean(),arr.real.std())
    print(f'K={K}: final-20k-events z mean Re {arr.real.mean():+.5f} imag {arr.imag.mean():+.5f} std {arr.real.std():.5f}  ({time.time()-t0:.0f}s)')
print('scan reference: Re -0.392 imag -0.219')
diffs=[results[k][0]-(-0.392) for k in (150,300,600)]
print('Re diffs from scan:', ' '.join(f'{d:+.2e}' for d in diffs))
if abs(diffs[0])>1e-9 and abs(diffs[1])>1e-12:
    r=diffs[0]/diffs[1]
    print(f'error ratio K150/K300: {r:.2f} -> per-depth decay factor {r**(1/150):.4f}')
