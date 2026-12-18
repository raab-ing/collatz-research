# -*- coding: utf-8 -*-
"""lane_error.py — where in depth does cocycle error first appear? (K=150)"""
import numpy as np
from event_cocycle import event_step, gap_of, ALPHA
def mw(n): return int(n/ALPHA)+1
K=150
npos=12000
maxlane=int(npos/ALPHA)+K+60
C=np.zeros(maxlane);Mre=np.zeros(maxlane);Mim=np.zeros(maxlane)
C[0]=1.0;Mre[0]=1.0
warr=np.arange(maxlane)
profs=[]
for n in range(1,npos+1):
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
    mx=C.max()
    if mx>1e200: C*=1e-200;Mre*=1e-200;Mim*=1e-200
    if mn-mw(n-1)==1:
        carr=np.array([C[mn+k] if mn+k<maxlane else 0.0 for k in range(K+1)])
        marr=np.array([complex(Mre[mn+k],Mim[mn+k]) if mn+k<maxlane else 0j for k in range(K+1)])
        profs.append((n,(n/ALPHA)%1.0,carr,marr))
# free-run cocycle from first event
n0,th0,c0,m0=profs[0]
Cc,Mcc=c0.copy(),m0.copy()
th=th0
# probe: at event positions 6000, 9000 compare per-depth values
probes={6000:None,9000:None,11000:None}
for i in range(1,len(profs)):
    n2,th2,c2,m2=profs[i]
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc;Mcc=Mcc/sc
    for P in probes:
        if probes[P] is None and n2>=P:
            # compare normalized profiles
            s_r=c2[0]
            cr=c2/s_r if s_r!=0 else c2
            mr=m2/s_r if s_r!=0 else m2
            print(f'--- probe at n={n2} ---')
            print('depth | count-err | mass-err (relative to lane-0 magnitude)')
            c0n=Cc[0] if Cc[0]!=0 else 1
            for k in [0,1,2,5,10,20,30,50,80,120,149]:
                cerr=abs(Cc[k]-cr[k])/abs(cr[0]) if abs(cr[0])>0 else 0
                merr=abs(Mcc[k]-mr[k])/abs(mr[0]) if abs(mr[0])>0 else 0
                print(f'  {k:3d}: count {cerr:.2e}  mass {merr:.2e}')
            probes[P]=True
