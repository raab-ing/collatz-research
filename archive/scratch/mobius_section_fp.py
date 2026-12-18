"""Self-consistent quasi-periodic section: find M(phi) s.t. M(phi)=d/dx G^{sec}_phi(x)|_{x=1}.
G^{sec} computed by backward iteration with r^s(phi)=g(phi)+M(phi).
Fixed-point iteration on M(phi) over a phase grid.
"""
import numpy as np, math
from mobius_affine import load_sequences
from pdet_dp import ALPHA
m=400000
g,r,muarr=load_sequences(m)
mu=muarr[:m]

# phase grid
nphi=256
phigrid=(np.arange(nphi)+0.5)/nphi
# g(phi): 2 iff phi>=2-alpha=0.4150375 ; else 1  (s=3 unclamped)
def g_of_phi(ph):
    return np.where(ph>=2-ALPHA,2.0,1.0)
gphi=g_of_phi(phigrid)

# M(phi) init: phase-bin mu on v>=300000 -> interp to grid
v=np.arange(m); phi_v=(ALPHA*(v-1))%1.0
mask=v>=300000
nb=800
bins=np.minimum((phi_v[mask]*nb).astype(int),nb-1)
Mb=np.full(nb,np.nan)
for b in range(nb):
    sel=bins==b
    if sel.sum()>3: Mb[b]=mu[mask][sel].mean()
ok=~np.isnan(Mb); Mfill=np.interp(np.arange(nb),np.where(ok)[0],Mb[ok])
binphi=(np.arange(nb)+0.5)/nb
M=np.interp(phigrid,binphi,Mfill)
print('M init range',M.min(),M.max(),'mean',M.mean())

# We need r^s as a function on the ORBIT: r^s_j = g(phi_j)+M(phi_j), phi_j={alpha(j-1)}.
# For backward iteration at time v we need r^s_j for j=v..v+N. Compute Rseq[j]=g(phi_j)+M(phi_j) for j=1..m-1.
def build_Rseq(M):
    # phi_j for j=1..m-1: {alpha(j-1)}
    phj=(ALPHA*(np.arange(0,m-1)))%1.0
    # interp M on phigrid (piecewise-const -> use nearest bin)
    idx=np.minimum((phj*nphi).astype(int),nphi-1)
    Mj=M[idx]
    gj=np.where(phj>=2-ALPHA,2.0,1.0)
    return gj+Mj   # length m-1, Rseq[j-1]=r^s_j

# backward section Gsec_v(x): iterate w<-T_j^{-1}(w), j=v+N-1..v, with rseq
def bwd_sec(x,v,rseq,N=300):
    w=0.5+0j; omx=1-x
    for j in range(v+N-1,v-1,-1):
        gj=int(round(rseq[j-1]- (rseq[j-1]-np.floor(rseq[j-1])))) # placeholder
    return w
# simpler: need g_j separately; store gseq too
def bwd_sec2(x,v,Rseq,gseq,N=300):
    w=0.5+0j; omx=1-x
    for j in range(v+N-1,v-1,-1):
        gj=gseq[j-1]; rj=Rseq[j-1]
        w=(1-w*omx*rj)/(x**gj)
    return w

# gseq for j=1..m-1
phj=(ALPHA*(np.arange(0,m-1)))%1.0
gseq=np.where(phj>=2-ALPHA,2,1).astype(np.int64)

# derivative estimate: M(phi_v) ~ (Gsec(1)-Gsec(x))/(1-x) extrapolate x->1
# use x in {0.9,0.95,0.98,0.99}; fit Gsec(x)=1+M(x-1)+c2(x-1)^2 -> solve for M
xs_fit=np.array([0.90,0.95,0.98,0.99])
def M_at_phase(v,Rseq):
    # compute Gsec at xs_fit for time v
    vals=np.array([bwd_sec2(x,v,Rseq,gseq,N=250) for x in xs_fit]).real
    # fit vals = 1 + M*(x-1) + c2*(x-1)^2 + c3*(x-1)^3  (least squares, 4 pts 3 params -> use 3)
    X=np.column_stack([xs_fit-1,(xs_fit-1)**2,(xs_fit-1)**3])
    y=vals-1
    coef,_,_,_=np.linalg.lstsq(X,y,rcond=None)
    return coef[0]  # M estimate

# choose v's spanning phases: pick v_k = round(k/alpha)+... just use v in a range, bin by phase
# For fixed-point: evaluate M_new at grid phases -> need v with phi_v ~ each grid phase.
# phi_v={alpha(v-1)} equidistributes; pick for each grid bin the largest v<350000 with that phase bin.
sel_v=np.arange(50000,350000)
sel_phi=(ALPHA*(sel_v-1))%1.0
sel_bins=np.minimum((sel_phi*nphi).astype(int),nphi-1)
# representative v per bin: the one closest to bin center phase
rep_v=np.full(nphi,-1)
for b in range(nphi):
    msk=sel_bins==b
    if msk.sum()>0:
        # pick v whose phase closest to center
        rep_v[b]=sel_v[msk][np.argmin(np.abs(sel_phi[msk]-(b+0.5)/nphi))]
print('rep_v coverage',np.sum(rep_v>0),'/',nphi)

Rseq=build_Rseq(M)
# one fixed-point sweep
Mnew=M.copy()
for b in range(nphi):
    if rep_v[b]>0:
        Mnew[b]=M_at_phase(int(rep_v[b]),Rseq)
print('Mnew range',Mnew.min(),Mnew.max())
print('|Mnew-M| max',np.abs(Mnew-M).max(),'mean',np.abs(Mnew-M).mean())
np.savez('mobius_Mphi.npz',phigrid=phigrid,M=M,Mnew=Mnew,rep_v=rep_v)
