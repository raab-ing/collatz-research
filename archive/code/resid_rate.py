# -*- coding: utf-8 -*-
"""resid_rate.py — measure R(n)=z(n)-M(theta(n)) decay directly.
M(theta) = binned mean of z over a LATE equilibrated window (reference section).
Then |R(n)| vs n gives the equilibration rate = what saturation lemma needs."""
import numpy as np
d=np.load('data/cst-dense-irr-1M.npz')
cr,ci=d['cr'],d['ci']; z=cr[:,0]+1j*ci[:,0]
alpha=np.log2(3.0); n=np.arange(len(z)); theta=(n/alpha)%1.0
# reference M: bin over LAST 150k positions (equilibrated)
nb=1440
n0=850000
idx=np.floor(theta[n0:]*nb).astype(int)%nb
cnt=np.bincount(idx,minlength=nb)
sr=np.bincount(idx,weights=z[n0:].real,minlength=nb)
si=np.bincount(idx,weights=z[n0:].imag,minlength=nb)
M=sr/np.maximum(cnt,1)+1j*si/np.maximum(cnt,1)
# interpolate M at arbitrary theta (periodic linear)
def Minterp(th):
    x=(th%1.0)*nb; i0=np.floor(x).astype(int)%nb; i1=(i0+1)%nb; f=x-np.floor(x)
    return M[i0]*(1-f)+M[i1]*f
# compute R(n) over full range in octave windows
print(' |R(n)| median per octave window (M from last 150k):')
for a,b in [(50000,100000),(100000,200000),(200000,400000),(400000,800000),(800000,1000000)]:
    m=(n>=a)&(n<b)&(cnt[np.floor(theta[n]*nb).astype(int)%nb]>0)
    R=z[n]-Minterp(theta[n])
    Rv=np.abs(R[m])
    print(f'  {a//1000}k-{b//1000}k: median {np.median(Rv):.3e}  mean {np.mean(Rv):.3e}  max {np.max(Rv):.3e}')
# also successive-increment |z(n+q)-z(n)| at lag 1054 vs n (the certificate increment)
q=1054
dz=np.abs(z[q:]-z[:-q]); nn=n[q:]
print(' lag-1054 |dz| median per window:')
for a,b in [(50000,100000),(100000,200000),(200000,400000),(400000,800000),(800000,990000)]:
    m=(nn>=a)&(nn<b)
    print(f'  {a//1000}k-{b//1000}k: {np.median(dz[m]):.3e}')
