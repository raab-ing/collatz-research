"""Compute c_{L,w}=C(L,w)/mu^L via local DP, extract d_{L,y}=c*L^1.5 vs theta_L.
Tests whether d_{L,y} converges (rate) or is purely quasi-periodic in theta_L."""
import math, numpy as np
from numba import njit

RHO=math.log(2)/math.log(3)   # ~0.6309  (the walk drift rho)
ALPHA=1.0/RHO
MU=2.0**(-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO)))  # 2^{H2(rho)}? check
# Actually mu = 2^{H_2(rho)} where H2 binary entropy; H2(rho)=-rho log2 rho -(1-rho)log2(1-rho)
H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO))
MU=2.0**H2
print("rho",RHO,"mu",MU,"check mu~1.9318")

@njit(cache=True)
def dp(Lmax):
    # c[L][w] rolling two rows; w in [0..L]
    # returns arrays at checkpoints: for each L store (w array, c array) -- too big.
    # Instead: store d_{L,y} for y on a fixed grid of clearance values.
    # y = w - L*rho ; we want c_{L,y} for y in a target set.
    # Simpler: store full c row at each L into a big (Lmax+1)x(Lmax+1) is too big.
    # Store c rows only at L in checkpoints list.
    pass

# memory-feasible: Lmax=6000, w up to L -> full table 6000x6001 doubles = 288MB. Too big.
# Rolling row + checkpoint rows at record L values only.
# But we want d_{L,y} for MANY L to see convergence -> store sparse: every L, the (theta,y,d) for y in fixed set.

@njit(cache=True)
def run(Lmax, ytargets):
    # ytargets: array of target clearances y (real). For each L, find w=round(L*rho+y)
    # and record d=c[L][w]*L^1.5 if w valid & on-coset-ish.
    # We'll just record for ALL integer w the (theta_L, y=w-Lrho, d) -- but that's big.
    # Compromise: record d for w such that y in [ymin,ymax] grid step 0.25.
    out_L=np.zeros(Lmax+1,dtype=np.int64)
    out_th=np.zeros(Lmax+1)
    # per-target-y series: for each ytarget index, arrays over L
    nt=len(ytargets)
    dser=np.full((nt,Lmax+1),np.nan)
    yser=np.zeros((nt,Lmax+1))
    prev=np.zeros(Lmax+2)  # c[L-1][w], index w
    cur=np.zeros(Lmax+2)
    prev[0]=1.0  # c[0,0]=1
    invmu=1.0/MU
    for L in range(1,Lmax+1):
        wmin=int(math.floor(L*RHO))+1
        wmax=L
        # zero cur beyond
        # c[L,w]=invmu*(c[L-1,w]+c[L-1,w-1]) for w in [wmin,wmax]; 0 below wmin
        # but must also enforce w>=wmin (killed). prev already has zeros below its wmin.
        s=0.0
        for w in range(wmin,wmax+1):
            val=prev[w]+prev[w-1]
            cur[w]=val*invmu
        # clear tail beyond wmax and below wmin
        for w in range(0,wmin): cur[w]=0.0
        for w in range(wmax+1,Lmax+2): cur[w]=0.0
        # record d for target y: w nearest to L*rho+y
        th=(L*RHO)%1.0
        out_L[L]=L; out_th[L]=th
        for iy in range(nt):
            yt=ytargets[iy]
            w=int(round(L*RHO+yt))
            if w<wmin or w>wmax: 
                dser[iy,L]=np.nan; yser[iy,L]=np.nan; continue
            y=w-L*RHO
            c=cur[w]
            dser[iy,L]=c*(L**1.5) if c>0 else np.nan
            yser[iy,L]=y
        # swap
        tmp=prev; prev=cur; cur=tmp
        # zero the new cur (old prev) region lazily: we overwrite [wmin,wmax] each L and zero rest; but stale values beyond wmax remain from 2 rows ago -> must clear
        # simpler: after swap, cur=old prev which has old data; we zero [0,wmin_next) and [wmax_next+1..) each iter anyway. But positions in [wmin,wmax] get overwritten. Positions outside are zeroed. OK but wmin grows so old high-w values? wmax=L grows too, always overwritten up to wmax. Beyond wmax zeroed. Below wmin zeroed. Safe.
    return out_L,out_th,dser,yser

if __name__=='__main__':
    Lmax=6000
    # target clearances spanning record range x_s^* ~ 0.5..8 ; use y values
    yt=np.array([0.6,1.2,1.8,2.5,3.2,4.0,5.0,6.0,7.0,8.0])
    L,th,dser,yser=run(Lmax,yt)
    np.savez('scratch/routeA_rate_dp.npz',L=L,th=th,dser=dser,yser=yser,yt=yt)
    # quick look: for each ytarget, print d at large L where defined
    for iy in range(len(yt)):
        d=dser[iy]; yy=yser[iy]
        idx=np.where(~np.isnan(d))[0]
        idx=idx[idx>1000]
        if len(idx)==0: 
            print(f'y~{yt[iy]}: no data'); continue
        print(f'y~{yt[iy]} (actual y~{np.nanmean(yy[idx]):.3f}): n={len(idx)} d range [{np.nanmin(d[idx]):.3f},{np.nanmax(d[idx]):.3f}] last5={d[idx[-5:]]}')
