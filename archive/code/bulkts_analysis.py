# -*- coding: utf-8 -*-
import numpy as np, math
ALPHA=math.log2(3.0)

for fn,lbl in [('data/bulkts-irr.npz','irrational'),('data/bulkts-rat19.npz','rational 19/12')]:
    d=np.load(fn)
    ts=d['ts']; mo=d['mo']
    ph=(ts/ALPHA)%1.0
    print(f'== {lbl}: {len(ts)} positions {ts[0]}..{ts[-1]}')
    # 1. phase-response: bin mean offset by phase over octave windows
    print('phase-response amplitude by octave (max-min of phase-binned mo):')
    for lo,hi in [(100000,150000),(150000,225000),(225000,300000)]:
        m=(ts>=lo)&(ts<hi)
        nb=24
        bins=np.linspace(0,1,nb+1)
        bm=[]; bc=[]
        for j in range(nb):
            mm=m&(ph>=bins[j])&(ph<bins[j+1])
            if mm.sum()>3:
                bm.append(mo[mm].mean()); bc.append(bins[j]+0.5/nb)
        bm=np.array(bm)
        print(f'  [{lo},{hi}): amp={bm.max()-bm.min():.3f} mean={bm.mean():.3f} at phase max={bc[np.argmax(bm)]:.2f} min={bc[np.argmin(bm)]:.2f}')
    # 2. widening: fit mo = a*ln(n) + phase-response — regress on ln(n) and cos/sin(2pi phase)
    x=np.log(ts); c2=np.cos(2*math.pi*ph); s2=np.sin(2*math.pi*ph)
    c4=np.cos(4*math.pi*ph); s4=np.sin(4*math.pi*ph)
    A=np.column_stack([x,c2,s2,c4,s4,np.ones(len(ts))])
    sol,res,rk,sv=np.linalg.lstsq(A,mo,rcond=None)
    pred=A@sol
    r2=1-((mo-pred)**2).sum()/((mo-mo.mean())**2).sum()
    print(f'fit mo = a*ln(n)+phase harmonics: a={sol[0]:.4f} per e-fold, R2={r2:.4f}')
    print(f'  -> mean offset grows ~{sol[0]:.3f} per e-fold' if sol[0]>0 else '  -> no widening')
    # residual after removing phase response: pure trend
    print()
