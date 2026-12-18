# -*- coding: utf-8 -*-
"""convergence: long cocycle run, compare section z(x) shape with scan M-curve."""
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA
K=150; nev=600000
Cc=np.zeros(K+1); Mcc=np.zeros(K+1,dtype=complex)
Cc[0]=1.0; Mcc[0]=1.0
th=(1/ALPHA)*0.37
t0=time.time()
windows={}
last=[]
for ev in range(nev):
    x=ALPHA*th
    x=(x+(2-ALPHA))%1.0
    th=x/ALPHA
    g=gap_of(th)
    Cc,Mcc=event_step(Cc,Mcc,th,g,K)
    sc=Cc[0] if Cc[0]!=0 else 1.0
    Cc=Cc/sc; Mcc=Mcc/sc
    z=Mcc[0]/Cc[0] if Cc[0]!=0 else 0
    w=ev//100000
    windows.setdefault(w,[]).append(z)
    if ev>=nev-30000: last.append((x,z))
print(f'elapsed {time.time()-t0:.0f}s')
print('Re z mean per 100k-event window:')
for w in sorted(windows):
    arr=np.array(windows[w])
    print(f'  {w*100000}-{(w+1)*100000}: Re {arr.real.mean():+.5f} imag {arr.imag.mean():+.5f} std {arr.real.std():.5f}')
# section comparison: bin last-30k-events z by x, compare scan M-curve same bins
xs=np.array([a for a,_ in last]); zs=np.array([b for _,b in last])
d=np.load('data/events-irr-4M.npz')
xscan=(d['ph']*ALPHA)%1.0; zscan=d['z']
nb=40
print()
print('section z(x) binned: cocycle vs scan (Re):')
diffs=[]
for i in range(nb):
    lo=i/nb; hi=(i+1)/nb
    mc=(xs>=lo)&(xs<hi); ms=(xscan>=lo)&(xscan<hi)
    if mc.sum()>5 and ms.sum()>5:
        zc=zs[mc].mean().real; zsc=zscan[ms].mean().real
        diffs.append(zc-zsc)
        if i%5==0: print(f'  x in [{lo:.2f},{hi:.2f}): cocycle {zc:+.5f} scan {zsc:+.5f} diff {zc-zsc:+.5f}')
diffs=np.array(diffs)
print(f'\nmean |cocycle-scan| diff: {np.abs(diffs).mean():.5f}  max {np.abs(diffs).max():.5f}')
