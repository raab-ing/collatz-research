# -*- coding: utf-8 -*-
"""Deep-scan sharpening analysis: multi-lag exponent estimates + plateau statistics."""
import numpy as np, math, sys

def expseries(z,n,q,cs,hw=0.09):
    dz=np.abs(z[q:]-z[:-q]); nn=n[q:]
    valid=~np.isnan(dz)&(dz>0)
    lg=np.log(nn[valid]);ly=np.log(dz[valid])
    out=[]
    for c in cs:
        m=(lg>=math.log(c)-hw)&(lg<=math.log(c)+hw)
        if m.sum()>20:
            A=np.vstack([lg[m],np.ones(m.sum())]).T
            sol,_,_,_=np.linalg.lstsq(A,ly[m],rcond=None)
            out.append(-sol[0])
        else: out.append(float('nan'))
    return out

f=sys.argv[1] if len(sys.argv)>1 else 'data/cst-dense-irr-1M.npz'
d=np.load(f)
n=np.arange(len(d['cr'])).astype(float)
z=d['cr'][:,0]+1j*d['ci'][:,0]
print('scan length:',len(z))

# CF convergent denominators of nu=1-1/alpha — lags with tiny recurrence error
# errors per step: 1054:3.97e-5, 24727:1.66e-5, 50508:6.6e-6, 125743:~2e-6?, 301994:?
nu=1-1/math.log2(3.0)
for q in [1054,24727,50508,125743,176251,301994]:
    print(f'lag {q}: recurrence drift/step {abs(q*nu-round(q*nu)):.2e}')
print()
cs=[150000,200000,250000,300000,400000,500000,700000,900000]
cs=[c for c in cs if c<len(z)-310000]
print('exponent by lag (rows) and window-center (cols):')
print('lag      '+'  '.join(f'{c//1000}k' for c in cs))
for q in [24727,50508,125743,301994]:
    if q<len(z)/3:
        es=expseries(z,n,q,cs)
        print(f'{q:<7} '+'  '.join(f'{e:.3f}' if not math.isnan(e) else ' - ' for e in es))
