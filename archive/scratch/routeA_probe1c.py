"""Route-A probe 1c: characterize psi_n*sqrt(n) — convergent? oscillating? vs frac(n*rho)?"""
import math, numpy as np

d=np.load('scratch/routeA_probe1b_out.npz')
psi=d['psi']; K=len(psi)-1
rho=1.0/math.log2(3.0); alpha=1.0/rho

ns=np.arange(2000, K+1)
# subsample densely but not too much for print
for n in list(range(2000,2100,7))+list(range(5000,5100,11))+list(range(20000,20100,13))+list(range(90000,90100,17)):
    v=psi[n]*math.sqrt(n)
    print(f'n={n:6d} psi*sqrt(n)={v:+.6e}  frac(n*rho)={ (n*rho)%1:.4f} frac(n*alpha)={(n*alpha)%1:.4f}')

# statistics of psi*sqrt(n) over windows
print('\nwindow stats of psi_n*sqrt(n):')
for lo,hi in [(2000,5000),(5000,20000),(20000,60000),(60000,100000)]:
    w=psi[lo:hi]*np.sqrt(np.arange(lo,hi))
    print(f'  [{lo},{hi}]: mean={w.mean():+.4e} std={w.std():.4e} min={w.min():+.4e} max={w.max():+.4e}')

# does it correlate with frac(n*rho)? bin by frac
fr=(ns*rho)%1
v=psi[ns]*np.sqrt(ns)
print('\ncorr psi*sqrt(n) with frac(n*rho):', np.corrcoef(fr,v)[0,1])
# try frac(n*alpha)
fr2=(ns*alpha)%1
print('corr with frac(n*alpha):', np.corrcoef(fr2,v)[0,1])
# maybe frac(n*log2(3)) same as frac(n*alpha) since alpha=log2(3)
# local slope of psi over long range
for lo,hi in [(2000,20000),(20000,100000)]:
    jj=np.arange(lo,hi); m=np.abs(psi[jj])>0
    s=np.polyfit(np.log(jj[m]),np.log(np.abs(psi[jj][m])),1)[0]
    print(f'slope [{lo},{hi}]: {s:.3f}')
