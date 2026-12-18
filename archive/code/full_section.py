# -*- coding: utf-8 -*-
"""full_section.py — extract converged full depth-resolved section state.
The invariant object is the joint (count,mass) depth profile as function of x."""
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA
def mw(n): return int(n/ALPHA)+1
maxlane=60
C=np.zeros(maxlane);Mre=np.zeros(maxlane);Mim=np.zeros(maxlane)
C[0]=1.0;Mre[0]=1.0
warr=np.arange(maxlane)
K=300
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
Cc,Mcc=c0.copy(),m0.copy()
th=th0
t0=time.time()
for ev in range(120000):
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc;Mcc=Mcc/sc
print(f'converged in {time.time()-t0:.0f}s — sampling section')
# sample: x-phase and full normalized profiles (count ratios + mass-per-count ratios)
xs=[];crat=[];mrat=[]
Ksample=60
for ev in range(100000):
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc;Mcc=Mcc/sc
    xs.append(x)
    crat.append((Cc[:Ksample]/Cc[0]).copy())
    mrat.append((Mcc[:Ksample]/Cc[0]).copy())
xs=np.array(xs)
crat=np.array(crat);mrat=np.array(mrat)
np.savez('data/full-section-k300.npz',x=xs,count_ratio=crat,mass_ratio=mrat)
print(f'saved {len(xs)} samples: x + count ratios + mass ratios to depth {Ksample}')
# quick characterization: how much do depth profiles vary with x?
for k in (0,1,2,5,10,20,40):
    col=crat[:,k]
    print(f'  depth {k:2d}: count-ratio mean {col.mean():.4f} std {col.std():.4f} range [{col.min():.4f},{col.max():.4f}]')
print('mass-ratio z(0) spread:')
z0=mrat[:,0]/crat[:,0]
print(f'  real mean {z0.real.mean():.4f} std {z0.real.std():.4f}')
