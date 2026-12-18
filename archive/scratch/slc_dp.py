"""SL-C probe: diffusive-endpoint killed pinned prob q_m(0,z), bridge survival U=q/p_free.

Walk: j_t ~ Bin(t,rho), S_t=j_t-t rho.  Killed if S_t<=0 (j_t<floor(t rho)+1).
q_m(0,J) = killed pinned prob at up-count J; clearance z = J - m rho.
p_free(m,J) = binom(m,J) rho^J (1-rho)^{m-J}.
U = q_m/p_free = bridge survival.

We run the killed DP once to nmax, storing full pinned rows at checkpoints.
At each checkpoint m, for every reachable J we get q_m and U vs clearance z.
"""
import numpy as np, math, sys, os, time
from numba import njit

RHO = math.log(2)/math.log(3)
SCR = os.path.dirname(os.path.abspath(__file__))

@njit(cache=True)
def minw_arr(nmax):
    mw = np.zeros(nmax+1, np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw

@njit(cache=True)
def dp_rows(nmax, checkpoints):
    """Return list of (t, row array) at each checkpoint t."""
    mw = minw_arr(nmax)
    W=nmax+2
    d=np.zeros(W); d[0]=1.0; nd=np.zeros(W)
    out_t=np.zeros(len(checkpoints),np.int64)
    out_rows=np.zeros((len(checkpoints),W))
    ci=0
    for t in range(1,nmax+1):
        mm=mw[t]
        for w in range(0,t+2): nd[w]=0.0
        lo = mw[t-1] if t-1>=1 else 0
        for w in range(lo,t):
            cw=d[w]
            if cw==0.0: continue
            if w>=mm: nd[w]+=cw*(1.0-RHO)
            if w+1>=mm and w+1<=t+1: nd[w+1]+=cw*RHO
        d,nd=nd,d
        if ci<len(checkpoints) and t==checkpoints[ci]:
            out_t[ci]=t; out_rows[ci]=d.copy(); ci+=1
    return out_t,out_rows

def logC(n,k):
    return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)

def free_prob(n,J):
    if J<0 or J>n: return 0.0
    return math.exp(logC(n,J)+J*math.log(RHO)+(n-J)*math.log(1-RHO))

if __name__=='__main__':
    nmax = int(sys.argv[1]) if len(sys.argv)>1 else 32000
    chk = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [4000,8000,16000,32000]
    chk=[c for c in chk if c<=nmax]
    t0=time.time()
    ts,rows = dp_rows(nmax, np.array(chk,np.int64))
    print('DP done %.1fs'%(time.time()-t0), 'ts=',ts)
    np.savez(os.path.join(SCR,'slc_rows.npz'), ts=ts, rows=rows)
    # quick dump: for each checkpoint, U(z) profile vs zeta
    for i,t in enumerate(ts):
        row=rows[i]
        # reachable J: floor(t rho)+1 .. t ; clearance z=J-t rho
        print('=== m=%d frac(m rho)=%.4f ==='%(t,(t*RHO)%1.0))
        for zeta in [0.4,0.7,1.0,1.4,1.8,2.2]:
            z = math.sqrt(RHO*(1-RHO))*zeta*math.sqrt(t)
            J = int(round(z + t*RHO))
            if J<0 or J>t: continue
            q=row[J]; pf=free_prob(t,J)
            if pf<=0 or q<=0: continue
            zact = J - t*RHO
            U = q/pf
            print('  zeta=%.2f J=%d z=%+.2f q=%.4e U=%.5e U*m=%.4e'%(zeta,J,zact,q,U,U*t))
