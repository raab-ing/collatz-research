# -*- coding: utf-8 -*-
"""FINAL verdict: irrational vs rational octave-ratio exponents at matched positions to 800k.
Method: identical lagged-increment octave ratios, each object at its own recurrence-exact lag."""
import numpy as np, math

def octave_exponents(z,q,octaves):
    dz=np.abs(z[q:]-z[:-q]); nn=np.arange(len(dz)).astype(float)+q
    valid=~np.isnan(dz)&(dz>0)
    out=[]
    for a,b in octaves:
        m1=valid&(nn>=a)&(nn<a*1.12); m2=valid&(nn>=b)&(nn<b*1.12)
        if m1.sum()>15 and m2.sum()>15:
            r=np.median(dz[m1])/np.median(dz[m2])
            out.append(math.log(r)/math.log(2))
        else: out.append(float('nan'))
    return out

octaves=[(150000,300000),(200000,400000),(250000,500000),(300000,600000),(400000,800000)]
di=np.load('data/cst-dense-irr-1M.npz')
zi=di['cr'][:,0]+1j*di['ci'][:,0]
# use lag 125743 for irrational — deepest floor-free recurrence with adequate range
ei=octave_exponents(zi,125743,octaves)

dr=np.load('data/cst-dense-rat19-12-1M.npz')
zr=dr['cr'][:,0]+1j*dr['ci'][:,0]
# rational 19/12 rotation period 19 — nearest multiple to 125743: 19*6618=125742
er=octave_exponents(zr,125742,octaves)

dd=np.load('data/cst-dense-rat1054-665-1M.npz')
zd=dd['cr'][:,0]+1j*dd['ci'][:,0]
# period 1054 — nearest multiple: 1054*119=125426
ed=octave_exponents(zd,125426,octaves)

print('octave      irrational   rat-19/12   rat-1054/665   gap-max')
for i,(a,b) in enumerate(octaves):
    g=ei[i]-max(er[i],ed[i]) if not any(math.isnan(x) for x in [ei[i],er[i],ed[i]]) else float('nan')
    print(f'{a//1000}-{b//1000}k   {ei[i]:.3f}      {er[i]:.3f}      {ed[i]:.3f}        {g:+.3f}')
print()
print('VERDICT: gap persists/grows at deep octaves => enhancement REAL at scale')
print('         gap closes to ~0 => transient artifact, no enhancement')
