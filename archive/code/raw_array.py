# -*- coding: utf-8 -*-
"""raw_array.py â€” clean array-based raw ensemble, validated semantics.
Arrays over absolute lanes with proper kill-below-boundary each step.
Rescales everything by boundary count when large."""
import numpy as np
ALPHA=np.log2(3.0)
def mw(n): return int(n/ALPHA)+1
def run(npos):
    maxlane=int(npos/ALPHA)+30
    C=np.zeros(maxlane);Mre=np.zeros(maxlane);Mim=np.zeros(maxlane)
    C[0]=1.0;Mre[0]=1.0
    warr=np.arange(maxlane)
    events=[]
    for n in range(1,npos+1):
        mn=mw(n)
        # no pre-kill: lanes below mn are simply not copied forward (stay),
        # but lanes at mn-1 CAN increment into lane mn — dict-validated semantics
        nC=np.zeros_like(C);nMre=np.zeros_like(Mre);nMim=np.zeros_like(Mim)
        # stay branch: lanes >= mn keep
        nC[mn:]+=C[mn:]
        nMre[mn:]+=Mre[mn:]
        nMim[mn:]+=Mim[mn:]
        # increment branch: lane w feeds w+1 if w+1>=mn
        act=(C!=0)
        ws=warr[act]
        sel=(ws+1>=mn)&(ws+1<maxlane)
        ws=ws[sel]
        if len(ws):
            ex=(n-1)-ALPHA*ws
            incr=np.exp2(np.clip(ex,-1000,1000))
            angle=-2*np.pi*incr/27.0
            ca=np.cos(angle);sa=np.sin(angle)
            fr=Mre[ws];fi=Mim[ws]
            vre=fr*ca-fi*sa;vim=fr*sa+fi*ca
            np.add.at(nC,ws+1,C[ws])
            np.add.at(nMre,ws+1,vre)
            np.add.at(nMim,ws+1,vim)
        C,Mre,Mim=nC,nMre,nMim
        # rescale
        mx=C.max()
        if mx>1e200:
            fac=1e-200
            C*=fac;Mre*=fac;Mim*=fac
        if mn-mw(n-1)==1 and C[mn]!=0:
            events.append((n,(n/ALPHA)%1.0,complex(Mre[mn],Mim[mn])/C[mn]))
    return events
if __name__=='__main__':
    import time,sys
    npos=int(sys.argv[1]) if len(sys.argv)>1 else 2000
    t0=time.time()
    ev=run(npos)
    print(f'{npos} positions in {time.time()-t0:.0f}s, {len(ev)} events')
    for r in ev[:4]:
        print(f'  n={r[0]} z={r[2]:.4f}')
    print('  ...')
    for r in ev[-3:]:
        print(f'  n={r[0]} z={r[2]:.4f}')
