"""pdet_gamma.py — extract the O(1/m) coefficient gamma of the frozen sigma-chain
   C(m,L) = Lam^m m^{-3/2} A (1 + gamma/m + ...), at record points (phase frozen).

   s=3: L=k-4, m=d-2, F=0 (pure Sturmian {1,2} word, sigma_m free).
   resid(m) = logC - m*logLam + 1.5*log m  =  logA + gamma/m + O(1/m^2).
"""
import math, json, time
import numpy as np
from pdet_dp import logC, ALPHA, LOGLAM

RECS = json.load(open('det_records_kd.json'))

def H_for(m):
    return int(3.2*math.sqrt(m*math.log(max(m,3))) + 80)

def main(mmax=21000):
    rows=[]
    t0=time.time()
    for k,d in RECS:
        m=d-2; L=k-4   # s=3
        if m<20 or m>mmax: continue
        H=H_for(m)
        lc,_=logC(m,L,H=H)
        resid=lc - m*LOGLAM + 1.5*math.log(m)
        rows.append((m,k,L,lc,resid))
        print(f"k={k:7d} m={m:7d} L={L:7d} logC={lc:.4f} resid={resid:.5f}  ({time.time()-t0:.0f}s)",flush=True)
    json.dump(rows, open('pdet_gamma_rows.json','w'))
    # fit resid = a0 + a1/m + a2/m^2  (and a3/m^3)
    ms=np.array([r[0] for r in rows],float)
    rs=np.array([r[4] for r in rows])
    for deg in [1,2,3]:
        # design: columns m^{-1}..m^{-deg}, plus constant
        A=np.vstack([np.ones_like(ms)]+[ms**(-j) for j in range(1,deg+1)]).T
        coef,res,_,_=np.linalg.lstsq(A,rs,rcond=None)
        pred=A@coef; rms=np.sqrt(np.mean((rs-pred)**2))
        print(f"deg={deg}: a0={coef[0]:.5f} gamma(=a1)={coef[1]:.5f} rms={rms:.2e}  coefs={np.round(coef,4)}")

if __name__=='__main__':
    import sys
    mmax=int(sys.argv[1]) if len(sys.argv)>1 else 21000
    main(mmax)
