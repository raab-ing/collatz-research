# -*- coding: utf-8 -*-
"""divergence_test.py — cocycle vs raw_array at matched events, error growth."""
import numpy as np
from raw_array import run as raw_run
from event_cocycle import event_step, gap_of, ALPHA
def mw(n): return int(n/ALPHA)+1
K=150
npos=30000
evs=raw_run(npos)
print(f'{len(evs)} events to {npos} positions')
# extract depth profiles from raw? — raw_array doesn't return profiles; instead
# seed cocycle with first-event state extracted via modified run hmm — simplest:
# use the z-value comparison — seed cocycle state aligned by running from
# a compact seed and compare z at matched positions after burn-in.
# better: rerun raw with profile capture at events
import raw_array
# monkey-patch: capture profiles by rerunning with recording
ALPHA_=ALPHA
maxlane=int(npos/ALPHA)+30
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
    mx=C.max()
    if mx>1e200:
        C*=1e-200;Mre*=1e-200;Mim*=1e-200
    if mn-mw(n-1)==1:
        carr=np.array([C[mn+k] if mn+k<maxlane else 0.0 for k in range(K+1)])
        marr=np.array([complex(Mre[mn+k],Mim[mn+k]) if mn+k<maxlane else 0j for k in range(K+1)])
        profs.append((n,(n/ALPHA)%1.0,carr,marr))
# now: seed cocycle at event 0 and compare per-event z going forward
n0,th0,c0,m0=profs[0]
Cc,Mcc=c0.copy(),m0.copy()
th=th0
rows=[]
for i in range(1,len(profs)):
    n2,th2,c2,m2=profs[i]
    x=ALPHA*th;x=(x+(2-ALPHA))%1.0;th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    scc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/scc;Mcc=Mcc/scc
    zc=Mcc[0]/Cc[0] if Cc[0]!=0 else 0
    zr=m2[0]/c2[0] if c2[0]!=0 else 0
    rows.append((n2,th,th2,zc,zr,abs(zc-zr)))
print('divergence trace:')
for r in rows[:5]:
    print(f'  n={r[0]:5d} zc={r[3].real:+.4f} zr={r[4].real:+.4f} err {r[5]:.2e}')
print('  ...')
for r in rows[len(rows)//2:len(rows)//2+3]:
    print(f'  n={r[0]:5d} zc={r[3].real:+.4f} zr={r[4].real:+.4f} err {r[5]:.2e}')
print('  ...')
for r in rows[-3:]:
    print(f'  n={r[0]:5d} zc={r[3].real:+.4f} zr={r[4].real:+.4f} err {r[5]:.2e}')
errs=np.array([r[5] for r in rows])
print(f'\nerror growth: median {np.median(errs):.2e} max {errs.max():.2e}')
print('error at quartile positions:', ' '.join(f'{errs[len(errs)*q//4]:.1e}' for q in range(1,4)))
ns=np.array([r[0] for r in rows])
for lo in range(0,30000,3000):
    m=(ns>=lo)&(ns<lo+3000)
    if m.any():
        print(f'  positions {lo}-{lo+3000}: median err {np.median(errs[m]):.2e} max {errs[m].max():.2e}')
