# -*- coding: utf-8 -*-
"""contraction_test.py — graph-transform contraction rate of the event cocycle.
Two-copy experiment: converged state vs perturbed copy, distance decay."""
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
# burn in reference copy
Ca,Ma=c0.copy(),m0.copy()
th=th0
for ev in range(60000):
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Ca,Ma=event_step(Ca,Ma,th,g,K)
    sc=Ca[0] if Ca[0]!=0 else 1.0
    Ca=Ca/sc;Ma=Ma/sc
print('reference converged')
# perturbed copy: multiply mass profile by small smooth perturbation, keep count
def mkpert(Ma,eps,mode):
    Mp=Ma.copy()
    if mode=='uniform':
        Mp=Mp*(1+eps)
    elif mode=='deep':
        w=np.arange(len(Mp))
        Mp=Mp*(1+eps*(w/len(Mp)))
    elif mode=='osc':
        w=np.arange(len(Mp))
        Mp=Mp*(1+eps*np.cos(2*np.pi*w/7.0))
    return Mp
def dist(M1,M2,C1,C2):
    # projective distance on mass-per-count ratios per lane, weighted by count share
    w=C1/(C1.sum()+1e-300)
    r1=M1/np.maximum(C1,1e-300);r2=M2/np.maximum(C2,1e-300)
    d=np.abs(r1-r2)
    return (w*d).sum()/(w.sum()+1e-300)
for mode in ('uniform','deep','osc'):
    Cb=Ca.copy();Mb=mkpert(Ma,1e-8,mode)
    thB=th
    ds=[]
    for ev in range(40000):
        x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
        xB=ALPHA*thB;xB=(xB+(2-ALPHA))%1.0;thB=xB/ALPHA
        g=gap_of(th);gB=gap_of(thB)
        Ca,Ma=event_step(Ca,Ma,th,g,K)
        sc=Ca[0] if Ca[0]!=0 else 1.0
        Ca=Ca/sc;Ma=Ma/sc
        Cb,Mb=event_step(Cb,Mb,thB,gB,K)
        scb=Cb[0] if Cb[0]!=0 else 1.0
        Cb=Cb/scb;Mb=Mb/scb
        if ev in (10,30,100,300,1000,3000,10000,30000,39999):
            ds.append((ev,dist(Ma,Mb,Ca,Cb)))
    print(f'{mode} perturbation decay:')
    for ev,dv in ds:
        print(f'  event {ev:6d}: dist {dv:.3e}')
