# -*- coding: utf-8 -*-
"""Bulk profile analysis: shape convergence, stationarity, rotation modulation."""
import numpy as np, math, sys
ALPHA=math.log2(3.0); nu=1-1/ALPHA

def analyze(fn,lbl):
    d=np.load(fn)
    profs=d['profs']; cps=d['checkpoints']
    print(f'== {lbl}: {len(cps)} checkpoints {cps[0]}..{cps[-1]}')
    # normalize each profile to sum 1
    P=[]
    for i in range(len(cps)):
        p=profs[i].copy()
        p[np.isnan(p)]=0
        s=p.sum()
        P.append(p/s if s>0 else p)
    P=np.array(P)
    # 1. shape convergence: successive-profile L1 distance vs position
    print('checkpoint  L1-dist to final   mean offset   tail mass k>60')
    fin=P[-1]
    for i in range(len(cps)-1):
        d1=np.abs(P[i]-fin).sum()
        mo=np.sum(np.arange(P.shape[1])*P[i])
        tm=P[i][60:].sum()
        if cps[i]>=3000:
            print(f'{cps[i]:8d}   {d1:.4f}          {mo:7.2f}      {tm:.4f}')
    # 2. final shape — print first 30 offsets normalized
    print('final profile shape (first 24 offsets):')
    print(' '.join(f'{x:.3f}' for x in fin[:24]))
    print()
    return cps,P

a=analyze('data/bulk-irr-300k.npz','irrational')
b=analyze('data/bulk-rat19-300k.npz','rational 19/12')
