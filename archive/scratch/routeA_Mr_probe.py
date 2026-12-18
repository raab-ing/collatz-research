"""routeA_Mr_probe.py — empirical estimate of M_r in |d_{L,y}-F(y,theta_L)| <= M_r L^{-1/2}.

Method: d_{L,y} -> F(y,theta) along theta-fibers (Cauchy).  For pairs (L,L') with
L' >> L, theta_L ~ theta_L' and y_L ~ y_L' (same bins),
    |d_L - d_L'| ~ M_r (L^{-1/2} - L'^{-1/2}) ~ M_r L^{-1/2}
so M_r ~ |d_L - d_L'| * sqrt(L).  Take sup over deep pairs.

Data: routeA_rate_dp.npz  (dser[iy,L] = c[L,w]*L^1.5 at w=round(L*rho+y_t),
                          th[L]=frac(L rho), yser[iy,L]=w-L*rho actual clearance).
"""
import numpy as np, math

z=np.load('scratch/routeA_rate_dp.npz')
L=z['L']; th=z['th']; dser=z['dser']; yser=z['yser']; yt=z['yt']
Lmax=int(L[-1])
print('Lmax',Lmax,'ytargets',yt)

# For each target-y series, build (L, theta, y, d) valid samples.
# We want pairs with L' >= 2L (so L'^{-1/2} <= 0.7 L^{-1/2}, gap ~ M_r L^{-1/2}(1-0.7))
# and |theta diff| small, |y diff| small.  Bin theta to TOL_TH, y to TOL_Y.
TOL_TH=0.01   # theta match tolerance
TOL_Y =0.15   # y match tolerance (d varies O(1) per unit y -> 0.15 gives ~15% noise)
MIN_L =800    # asymptotic regime

def pairs_for(iy):
    d=dser[iy]; y=yser[iy]
    idx=np.where(~np.isnan(d) & (L>=MIN_L))[0]
    # returns list of (L,th,y,d)
    return [(int(L[i]),float(th[i]),float(y[i]),float(d[i])) for i in idx]

# Collect all samples across target-y series, tagged by (theta_bin, y_bin)
# theta_bin width 2*TOL_TH, y_bin width 2*TOL_Y -> cells; within a cell all pairs are matches.
THW=2*TOL_TH; YW=2*TOL_Y
cells={}
for iy in range(len(yt)):
    for (l,t,yv,dv) in pairs_for(iy):
        key=(int(t//THW), int(yv//YW))
        cells.setdefault(key,[]).append((l,t,yv,dv))

# For each cell, for each sample with L in [MIN_L, Lmax/2], find partner with L'>=1.8L
# maximizing |d-d'|*sqrt(L) (proxy for M_r).  Restrict |theta diff|<TOL_TH, |y diff|<TOL_Y explicitly.
best=[]   # (M_r_proxy, L, L', dtheta, dy)
for key,samp in cells.items():
    samp.sort()
    n=len(samp)
    for a in range(n):
        l,t,yv,dv=samp[a]
        if l>Lmax*0.55: continue
        # look at later samples with L'>=1.8*l
        for b in range(a+1,n):
            l2,t2,yv2,dv2=samp[b]
            if l2<1.8*l: continue
            if abs(t-t2)>TOL_TH or abs(yv-yv2)>TOL_Y: continue
            # M_r proxy: |dv-dv2| / (l^-0.5 - l2^-0.5)   [exact Cauchy-rate form]
            denom=l**-0.5 - l2**-0.5
            if denom<=0: continue
            mr=abs(dv-dv2)/denom
            best.append((mr,l,l2,abs(t-t2),abs(yv-yv2),dv,dv2))

best.sort(reverse=True)
print('\ntop M_r proxies:',len(best))
for row in best[:15]:
    print('  M_r~%.3f  L=%d L\'=%d  dth=%.4f dy=%.3f  d=%.3f d\'=%.3f'%row)
if best:
    arr=np.array([b[0] for b in best])
    print('\nM_r proxy: max %.3f  p99 %.3f  median %.3f'%(arr.max(),np.percentile(arr,99),np.median(arr)))
    # conservative: take a high percentile as M_r estimate (max is noisy single-pair)
    print('suggested M_r ~ %.2f (p99)'%np.percentile(arr,99))
