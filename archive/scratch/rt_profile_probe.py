"""Dump full killed-pinned clearance profile q_t(j) at dense t.

For each emitted t, save q_t(j) for every j whose clearance yhat=j-t*rho lies
in [ylo,yhi].  Post-process: M_t = mean over the profile of
    q_t(j) * t^1.5 * sqrt(2 pi sig2) / V_asc(yhat)
which -> c0 * (1 + lam t^-1/2 + <B/A> t^-1 + ...).  lam is y-independent so
profile-averaging isolates it from quasi-periodic noise.
"""
import math, numpy as np, sys, time, json
from numba import njit

RHO = math.log(2.0)/math.log(3.0)
SIG2 = RHO*(1.0-RHO)

_va = np.load('V_renewal_grid.npy'); _VAX=_va[0]; _VAV=_va[1]
def V_asc(x): return float(np.interp(x,_VAX,_VAV))

@njit(cache=True)
def dp_profile(Lmax, rho, t0emit, fine, ylo, yhi):
    # returns list of (t, j, q) triples; j ranges over clearance band
    dist = np.zeros(Lmax+2); dist[0]=1.0
    ts=[]; js=[]; qs=[]
    for t in range(1, Lmax+1):
        nd = np.zeros(Lmax+2)
        b = int(math.floor(t*rho))+1
        for jp in range(b, t+1):
            s=0.0
            if jp <= t-1:
                s += (1.0-rho)*dist[jp]
            jm = jp-1
            if jm <= t-1:
                s += rho*dist[jm]
            nd[jp]=s
        dist=nd
        if t>=t0emit and (t-t0emit)%fine==0:
            jlo=int(math.ceil(t*rho+ylo)); jhi=int(math.floor(t*rho+yhi))
            for j in range(jlo,jhi+1):
                if 0<=j<=Lmax+1 and dist[j]>0:
                    ts.append(t); js.append(j); qs.append(dist[j])
    return np.array(ts),np.array(js),np.array(qs)

if __name__=='__main__':
    Lmax=int(sys.argv[1]) if len(sys.argv)>1 else 32000
    t0=int(sys.argv[2]) if len(sys.argv)>2 else 2000
    fine=int(sys.argv[3]) if len(sys.argv)>3 else 100
    ylo=float(sys.argv[4]) if len(sys.argv)>4 else 0.5
    yhi=float(sys.argv[5]) if len(sys.argv)>5 else 9.0
    tstart=time.time()
    ts,js,qs=dp_profile(Lmax,RHO,t0,fine,ylo,yhi)
    print(f'DP Lmax={Lmax} emit[{t0}..{ts.max()} step{fine}] rows={len(ts)} in {time.time()-tstart:.1f}s',file=sys.stderr)
    out=[]
    for t,j,q in zip(ts,js,qs):
        yh=j-t*RHO
        R=q*(t**1.5)*math.sqrt(2*math.pi*SIG2)/V_asc(yh)
        out.append((t,yh,q,R))
    np.save('rt_profile_out.npy',np.array(out))
    print('wrote rt_profile_out.npy rows',len(out),file=sys.stderr)
