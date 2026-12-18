"""Dense-sampling pinned LLT rate probe.

Run killed DP to Lmax; at every `fine` steps (and at coarse checkpoints),
for each target clearance y, record:
   t, y, yhat=j-t*rho, q_t(j), qt_t(j)  (untwisted / twisted pinned probs)
Then post-process offline: R_t = q*t^1.5*sqrt(2pi sig2)/V_asc(yhat),
B*t/V_asc, Phi=qt/q.  Dense sampling lets us average over the quasi-period.
"""
import math, numpy as np, sys, time, json
from numba import njit

RHO = math.log(2.0)/math.log(3.0)
SIG2 = RHO*(1.0-RHO)
THETA = 2.0*math.pi/27.0
VTHRESH = 30.0

_va = np.load('V_renewal_grid.npy'); _VAX=_va[0]; _VAV=_va[1]
def V_asc(x): return float(np.interp(x,_VAX,_VAV))

@njit(cache=True)
def dp_emit(Lmax, rho, theta, vthresh, t0emit, fine, ytargets):
    """Emit q_t(j_y), qt_t(j_y) for j_y=round(t*rho+y) at t=t0emit,t0emit+fine,...
    Returns arrays (nrec, ny) for q,qt and tvals."""
    ny = len(ytargets)
    # upper bound on records
    nrec = (Lmax - t0emit)//fine + 2
    qs = np.zeros((nrec, ny)); qts = np.zeros((nrec, ny), dtype=np.complex128)
    yhs = np.zeros((nrec, ny))
    ts  = np.zeros(nrec)
    dist = np.zeros(Lmax+2); dist[0]=1.0
    cdist = np.zeros(Lmax+2, dtype=np.complex128); cdist[0]=1.0+0.0j
    rec = 0; next_emit = t0emit
    for t in range(1, Lmax+1):
        nd = np.zeros(Lmax+2); ncd = np.zeros(Lmax+2, dtype=np.complex128)
        b = int(math.floor(t*rho))+1
        for jp in range(b, t+1):
            s=0.0; sc=0.0+0.0j
            if jp <= t-1:
                s += (1.0-rho)*dist[jp]; sc += (1.0-rho)*cdist[jp]
            jm = jp-1
            if jm <= t-1:
                v = jm-(t-1)*rho
                if dist[jm] != 0.0:
                    s += rho*dist[jm]
                    if v < vthresh:
                        twr=-theta*(3.0**(-v)); cw=complex(math.cos(twr),math.sin(twr))
                        sc += rho*cw*cdist[jm]
                    else:
                        sc += rho*cdist[jm]
            nd[jp]=s; ncd[jp]=sc
        dist=nd; cdist=ncd
        if t>=t0emit and t>=next_emit:
            ts[rec]=t
            for iy in range(ny):
                j=int(round(t*rho+ytargets[iy]))
                if j>=0 and j<=Lmax+1:
                    qs[rec,iy]=dist[j]; qts[rec,iy]=cdist[j]
                    yhs[rec,iy]=j-t*rho
            rec+=1; next_emit=t+fine
    return ts[:rec], yhs[:rec], qs[:rec], qts[:rec]

if __name__=='__main__':
    Lmax=int(sys.argv[1]) if len(sys.argv)>1 else 32000
    t0=int(sys.argv[2]) if len(sys.argv)>2 else 4000
    fine=int(sys.argv[3]) if len(sys.argv)>3 else 50
    ytargets=np.array([0.3,0.7,1.2,1.8,2.5,3.5,5.0,8.0])
    tstart=time.time()
    ts,yhs,qs,qts=dp_emit(Lmax,RHO,THETA,VTHRESH,t0,fine,ytargets)
    print(f'DP Lmax={Lmax} emit[{t0}..{ts[-1]} step{fine}] n={len(ts)} in {time.time()-tstart:.1f}s',file=sys.stderr)
    # post-process
    out=[]
    for i in range(len(ts)):
        t=ts[i]
        for iy,y in enumerate(ytargets):
            q=qs[i,iy]; qt=qts[i,iy]; yh=yhs[i,iy]
            if q<=0: continue
            j=int(round(t*RHO+y))
            R=q*(t**1.5)*math.sqrt(2*math.pi*SIG2)/V_asc(yh)
            pf=0.0
            if 0<=j<=t:
                pf=math.exp(math.lgamma(t+1)-math.lgamma(j+1)-math.lgamma(t-j+1)
                            +j*math.log(RHO)+(t-j)*math.log(1-RHO))
            Bt=q/pf*t if pf>0 else float('nan')
            out.append((t,y,yh,q,qt.real,qt.imag,R,Bt,qt.real/q,qt.imag/q))
    json.dump(out,open('rt_dense_out.json','w'))
    print('wrote rt_dense_out.json rows',len(out),file=sys.stderr)
