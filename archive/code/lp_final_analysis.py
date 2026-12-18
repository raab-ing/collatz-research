# -*- coding: utf-8 -*-
"""Final renormalization-structure analysis on the 300k dense scan.
Key measurements:
1. recurrence-floor cascade across spacings 1054 / 24727 / 50508
2. lagged-increment decay exponents at lag 24727 past the CF boundary
3. phase-averaged exponent comparison pre/post the x23 scale boundary
"""
import numpy as np, math
ALPHA=math.log2(3.0); nu=1-1/ALPHA

d=np.load('data/cst-dense-irr-300k.npz')
cr,ci=d['cr'],d['ci']
z=cr[:,0]+1j*ci[:,0]
n=np.arange(len(z))
valid=~np.isnan(z.real)
print('scan range:',len(z),'valid frac',valid.mean())

# --- 1. recurrence subseries at multiple spacings: increment medians per octave
print()
print('=== floor cascade: median |increment| in octave windows, by recurrence spacing ===')
header='spacing   ' + '  '.join(f'{a//1000}k-{b//1000}k' for a,b in [(10,20),(20,40),(40,80),(80,160),(160,300)])
print(header)
for q in [1054,24727,50508]:
    row=f'q={q:<7}'
    for a,bb in [(10000,20000),(20000,40000),(40000,80000),(80000,160000),(160000,295000)]:
        idx=np.arange(481,len(z)-q-1,1054) if q==1054 else np.arange(481,len(z)-q-1,max(q,1054))
        # use lagged increments at lag q for ALL positions (dense) instead of sparse subseries
        dz=np.abs(z[q:]-z[:-q])
        nn=n[q:]
        m=(nn>=a)&(nn<bb)&valid[q:]&valid[:-q]
        if m.sum()>10:
            row+=f'  {np.median(dz[m]):.2e} '
        else:
            row+='     -   '
    print(row)
print()
print('recurrence errors per step: q1054:', abs(1054*nu-round(1054*nu)),
      ' q24727:', abs(24727*nu-round(24727*nu)),
      ' q50508:', abs(50508*nu-round(50508*nu)))

# --- 2. lag-24727 increments: local decay exponent across the boundary
print()
print('=== lag-24727 increment decay: median in sliding windows ===')
q=24727
dz=np.abs(z[q:]-z[:-q]); nn=n[q:]
for a,bb in [(20000,40000),(40000,80000),(80000,120000),(120000,180000),(180000,240000),(240000,275000)]:
    m=(nn>=a)&(nn<bb)
    if m.sum()>10:
        print(f'  {a//1000}k-{bb//1000}k: median {np.median(dz[m]):.3e}')
