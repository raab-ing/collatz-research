"""Measure drift: backward section with actual r_v vs clean r^s_v=g_v+M(phi_v).
M(phi) estimated by phase-binning mu_v on v in [300k,400k]."""
import numpy as np, math
from mobius_affine import load_sequences
from pdet_dp import ALPHA
m=400000
g,r,muarr=load_sequences(m)
# estimate M(phi): bin mu_v by phase on v>=300000
v=np.arange(m)
phi=(ALPHA*(v-1))%1.0
mask=v>=300000
nb=400
bins=np.minimum((phi[mask]*nb).astype(int),nb-1)
M=np.full(nb,np.nan)
for b in range(nb):
    sel=bins==b
    if sel.sum()>3: M[b]=muarr[mask][sel].mean()
ok=~np.isnan(M); Mfill=np.interp(np.arange(nb),np.where(ok)[0],M[ok])
# M(phi_v) for all v via bin center lookup (piecewise const) -> use interp on bin centers
binphi=(np.arange(nb)+0.5)/nb
Mofphi=lambda ph: np.interp(ph,binphi,Mfill)
# r^s_v = g_v + M(phi_v); phi_v={alpha(v-1)}
phi_v=(ALPHA*(np.arange(1,m))%1.0)  # phi for v=1..m-1 -> index v-1
rs=g+Mofphi(phi_v)
print('rs range',rs.min(),rs.max(),'vs r range',r.min(),r.max())
# difference r-rs should be ~delta_v ~1/v
# backward section at x=0.9 for several v with r vs rs
def bwd(x,v,rseq,N=500,w0=0.5):
    w=0.5+0j; omx=1-x
    for j in range(v+N-1,v-1,-1):
        gj=int(g[j-1]); rj=rseq[j-1]
        w=(1-w*omx*rj)/(x**gj)
    return w.real
for x in [0.5,0.9]:
    print(f'--- x={x}: |Gsec_r - Gsec_rs| vs v ---')
    for v in [50000,100000,200000,300000,399000]:
        if v+500>=m: N=m-v-1
        else: N=500
        a=bwd(x,v,r,N); b=bwd(x,v,rs,N)
        print(f'v={v}: diff={abs(a-b):.3e}  (1/v={1/v:.1e})')
