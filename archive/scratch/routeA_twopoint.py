"""Two-point killed kernel k_n(s,y): {0,+1} paths u_0=0 -> u_n=N=y+n*rho-s,
staying u_t > t*rho - s  (clearance V_t = s+u_t-t*rho > 0), t=1..n.
k_n = K/mu^n. Check k_n * n^{3/2} two-sided bounded (Route A' extension)."""
import math, numpy as np
from numba import njit
RHO=math.log(2)/math.log(3); H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2

@njit(cache=True)
def kn(nmax, svals, yvals):
    # for each (s,y): DP over t, u. N=y+n*rho-s must be ~integer.
    ns=len(svals); ny=len(yvals)
    out=np.full((ns,ny,nmax+1),np.nan)
    for isv in range(ns):
        s=svals[isv]
        for iy in range(ny):
            y=yvals[iy]
            # DP arrays indexed by u (0..n)
            dp=np.zeros(nmax+2); dp[0]=1.0   # u_0=0 count (unnormalized K)
            # iterate t=1..nmax, but we need result at each n for this (s,y)
            # store dp per n? memory heavy. Instead: for each n, N differs.
            # Do: run DP once storing all n snapshots is O(n^2). nmax=400 ok.
            snaps=[]
            cur=dp.copy()
            snaps.append(cur.copy())
            for t in range(1,nmax+1):
                nxt=np.zeros(nmax+2)
                # boundary: u_t >= floor(t*rho - s)+1  (u_t > t rho - s)
                umin=int(math.floor(t*RHO - s - 1e-12))+1
                for u in range(max(umin,0), min(t,nmax+1)):
                    val=0.0
                    if u<=t-1: val+=cur[u]      # stay (u_t=u, from u_{t-1}=u)
                    if u-1>=0:  val+=cur[u-1]    # up (u_t=u, from u_{t-1}=u-1)
                    nxt[u]=val
                cur=nxt; snaps.append(cur.copy())
            for n in range(1,nmax+1):
                N=int(round(y+n*RHO-s))
                # require N ~ y+n rho - s exactly (coset); check
                if abs(N-(y+n*RHO-s))>1e-6: continue
                if N<0 or N>nmax: continue
                K=snaps[n][N] if N<len(snaps[n]) else 0.0
                out[isv,iy,n]=K/(MU**n)
    return out

if __name__=='__main__':
    svals=np.array([0.3,1.0,2.0,4.0])
    yvals=np.array([0.5,1.0,2.0,4.0])
    nmax=400
    r=kn(nmax,svals,yvals)
    ns=len(svals); ny=len(yvals)
    for isv in range(ns):
        for iy in range(ny):
            vals=r[isv,iy]
            idx=np.where(~np.isnan(vals))[0]
            idx=idx[idx>50]
            if len(idx)==0: continue
            kn_=vals[idx]*idx**1.5
            print(f's={svals[isv]:.1f} y={yvals[iy]:.1f}: n in [{idx.min()},{idx.max()}] '
                  f'k*n^1.5 range[{np.nanmin(kn_):.3f},{np.nanmax(kn_):.3f}] med{np.nanmedian(kn_):.3f}')
