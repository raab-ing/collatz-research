import math, numpy as np, sys, os
sys.path.insert(0,'scratch')
from killed_pinned_dp import run_dp, V_desc, V_asc, RHO

# For each checkpoint n, dist[J]=q_n(0,J) for all J. y=J-n*rho.
# Build M_n(y)=q_n(0,J)*n^1.5/V_asc(y) on a fine y-grid via nearest-J.
# Track M_n(y) vs n at fixed y-grid points; fit convergence rate.
ns=[400,800,1600,3200,6400]
ygrid=np.arange(0.3,6.0,0.15)
# store M_n interpolated on ygrid
Mall={}
for n in ns:
    rows,surv,dist=run_dp(n,RHO,0.0)
    Jmax=len(dist)-1
    ys=np.array([j-n*RHO for j in range(Jmax)])
    # only J with y in grid range and q>0
    M=np.full(Jmax,np.nan)
    for j in range(Jmax):
        y=j-n*RHO
        if 0.05<y<8 and dist[j]>0:
            M[j]=dist[j]*(n**1.5)/V_asc(y)
    # interpolate onto ygrid (nearest valid)
    vals=np.interp(ygrid, ys[np.isfinite(M)], M[np.isfinite(M)])
    Mall[n]=vals
    print('n=%d done'%n)
# for each ygrid point, fit M_n = Minf + a/n + b/sqrt(n) over n (need >=3 pts, use all 5)
print('\ny     M(400)   M(800)   M(1600)  M(3200)  M(6400)   fit_inf  a/n    b/sqrt')
for i,y in enumerate(ygrid):
    Ms=np.array([Mall[n][i] for n in ns])
    nn=np.array(ns,float)
    # fit Minf + a/n + b/sqrt(n): columns [1/n, 1/sqrt(n), 1]
    A=np.vstack([1/nn,1/np.sqrt(nn),np.ones(len(nn))]).T
    coef,res,_,_=np.linalg.lstsq(A,Ms,rcond=None)
    resid=Ms-A@coef
    print('%.2f  '%y + ' '.join('%.4f'%v for v in Ms) + '  %.4f  %6.3f %6.3f  rms=%.1e'%(coef[2],coef[0],coef[1],np.sqrt((resid**2).mean())))
