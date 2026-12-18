# -*- coding: utf-8 -*-
"""The matched-position control verdict: irrational vs rational exponent descent."""
import numpy as np, math

def exponents(z,n,q,centers,hw=0.10):
    dz=np.abs(z[q:]-z[:-q]); nn=n[q:]
    valid=~np.isnan(dz)&(dz>0)
    lg=np.log(nn[valid]);ly=np.log(dz[valid])
    out=[]
    for c in centers:
        m=(lg>=math.log(c)-hw)&(lg<=math.log(c)+hw)
        if m.sum()>20:
            A=np.vstack([lg[m],np.ones(m.sum())]).T
            sol,_,_,_=np.linalg.lstsq(A,ly[m],rcond=None)
            out.append(-sol[0])
        else: out.append(float('nan'))
    return out

centers=[110000,150000,200000,240000,270000]
di=np.load('data/cst-dense-irr-300k.npz')
ni=np.arange(len(di['cr'])).astype(float)
zi=di['cr'][:,0]+1j*di['ci'][:,0]

# irrational: lag 50508 (deep recurrence)
ei=exponents(zi,ni,50508,centers)

# rational 19/12: lag must be multiple of 19 — 50559 = 19*2661
dr=np.load('data/cst-dense-rat19-12-300k.npz')
nr=np.arange(len(dr['cr'])).astype(float)
zr=dr['cr'][:,0]+1j*dr['ci'][:,0]
er=exponents(zr,nr,50559,centers)

print('center    irrational   rational-19/12   difference')
for i,c in enumerate(centers):
    print(f'{c//1000}k        {ei[i]:.3f}      {er[i]:.3f}          {ei[i]-er[i]:+.3f}')
print()
print('VERDICT KEY:')
print('  irrational ~2.45 plateau vs rational descending to 2.0 => enhancement REAL')
print('  both curves matching => transient artifact, enhancement DEAD')

# deep convergent 1054/665 — rotation period 1054 — nearest lag multiple: 50592 = 1054*48
try:
    dd=np.load('data/cst-dense-rat1054-665-300k.npz')
    nd=np.arange(len(dd['cr'])).astype(float)
    zd=dd['cr'][:,0]+1j*dd['ci'][:,0]
    ed=exponents(zd,nd,50592,centers)
    print()
    print('center    rat-1054/665')
    for i,c in enumerate(centers):
        print(f'{c//1000}k        {ed[i]:.3f}')
except Exception as e:
    print('1054 scan not ready:',e)
