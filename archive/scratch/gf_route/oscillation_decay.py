"""Does the Bnorm[t] = B(t)*t^1.5/mu^t oscillation decay with t?
If amplitude ~ const -> almost-periodic coefficients -> natural boundary on |z|=1/mu.
If ~ t^{-delta} -> isolated-singularity corrections survive.

Also: what drives the oscillation? correlate Bnorm[t] with frac(t*rho),
minw[t]-t*rho (boundary sawtooth), and endpoint-clearance distribution.
"""
import numpy as np, math, json

d=np.load('scratch/gf_route/pinned.npz')
Bnorm=d['Bnorm']; rho=float(d['rho']); mu=float(d['mu']); MAXL=int(d['MAXL'])
MAXL=int(MAXL)

ts=np.arange(len(Bnorm))
valid=ts>=50
# oscillation: detrend by local mean (window ~ 21) then measure amplitude in windows
def local_std(t0,t1):
    seg=Bnorm[t0:t1]
    seg=seg[seg>0]
    # remove smooth trend via polyfit deg2
    tt=np.arange(len(seg))
    c=np.polyfit(tt,seg,2)
    r=seg-np.polyval(c,tt)
    return seg.mean(), r.std(), r.std()/seg.mean()

print('window   mean    resid-std   rel-std')
for t0 in range(60, MAXL-400, 200):
    m,s,rs=local_std(t0,t0+400)
    print(f'{t0:5d}-{t0+400}: {m:.4f}  {s:.4f}  {rs:.4f}')

# correlate Bnorm[t] with frac(t*rho) and with distance-to-boundary sawtooth
# minw[t]-t*rho = 1 - frac(t*rho) (in (0,1))
fr=np.array([ (t*rho)%1.0 for t in ts])
saw=np.array([ (int(math.floor(t*rho))+1) - t*rho for t in ts])  # =1-frac(t rho)
for t0,t1 in [(500,700),(1000,1200),(1500,1700),(1900,2000)]:
    seg=Bnorm[t0:t1]; f=fr[t0:t1]; s=saw[t0:t1]
    c1=np.corrcoef(seg,f)[0,1]; c2=np.corrcoef(seg,s)[0,1]
    print(f't={t0}-{t1}: corr(Bnorm,frac(trho))={c1:+.3f} corr(Bnorm,sawtooth)={c2:+.3f}')

# Is Bnorm[t] maybe ~ A + B*cos(2*pi*frac-ish)? print Bnorm vs frac for a window
print('\nsample t, Bnorm, frac(t*rho):')
for t in range(1990,2001):
    print(f'  t={t} Bnorm={Bnorm[t]:.4f} frac={fr[t]:.4f}')
