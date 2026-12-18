# -*- coding: utf-8 -*-
"""section_extract.py — invariant section z(x) from converged K=600 cocycle."""
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA
def mw(n): return int(n/ALPHA)+1
maxlane=60
C=np.zeros(maxlane);Mre=np.zeros(maxlane);Mim=np.zeros(maxlane)
C[0]=1.0;Mre[0]=1.0
warr=np.arange(maxlane)
K=600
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
burn=100000
for ev in range(burn):
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc;Mcc=Mcc/sc
print(f'burn-in {burn} events in {time.time()-t0:.0f}s')
# record section samples
xs=[];zs=[]
nsamp=200000
for ev in range(nsamp):
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc;Mcc=Mcc/sc
    xs.append(x)
    zs.append(Mcc[0]/Cc[0] if Cc[0]!=0 else 0)
xs=np.array(xs);zs=np.array(zs)
np.savez('data/section-k600.npz',x=xs,z=zs)
print(f'{nsamp} samples saved — total {time.time()-t0:.0f}s')
# quick structure scan: bin by x, look at within-bin spread (jumps => bimodal bins)
nb=200
print('largest within-bin z spreads (jump indicators):')
spreads=[]
for i in range(nb):
    lo=i/nb;hi=(i+1)/nb
    m=(xs>=lo)&(xs<hi)
    if m.sum()>10:
        zz=zs[m]
        sp=np.abs(zz-zz.mean()).max()
        spreads.append((sp,(lo+hi)/2,m.sum()))
spreads.sort(reverse=True)
for sp in spreads[:12]:
    print(f'  x~{sp[1]:.4f}: spread {sp[0]:.4f} ({sp[2]} pts)')
