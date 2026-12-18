"""det_rate2.py — dense measurement of C(L,m) asymptotic and its 1/L rate.

C(L,m) = ballotPosWeight(L,m): paths t=1..L, w_0=0, Dw in{0,1}, w_t>t rho, w_L=m.
q_L(m) = C * rho^m (1-rho)^{L-m}  (killed pinned prob).
Profile Pi(x) = u_c^{-x} V_asc(x);  G(x) = (2 pi sig^2)^{-1/2} Pi(x).
Conjecture: C = mu^L L^{-3/2} G(x_L) (1 + c(x_L)/L + ...), x_L = m - L rho.

We run the windowed killed DP once per L (all endpoints m at once) and
extract M_L(x)= C L^{3/2}/(mu^L Pi(x_L)) -> should -> (2 pi sig^2)^{-1/2}=0.8267.
"""
import math, os, json, sys, time
import numpy as np
from det_killed_dp import ballot_dp_window, logC_from_q, RHO, MU, LOGMU, UC, LOGUC, V_asc

SIG2 = RHO*(1-RHO)
NORM = 1.0/math.sqrt(2*math.pi*SIG2)   # (2 pi sig^2)^-1/2 ~ 0.8267
XMAX = 13.0

def Pi(x):
    return math.exp(-x*LOGUC)*V_asc(x)

def run_L(L, xlo=0.02, xhi=12.5):
    jcap = int(math.ceil(L*RHO)) + int(math.ceil(xhi)) + 3
    dist = ballot_dp_window(L, jcap=jcap, A=80.0, B=10.0)
    mlo = int(math.floor(L*RHO))+1
    mhi = min(jcap, int(math.floor(L*RHO + xhi)))
    out=[]
    for m in range(mlo, mhi+1):
        xL = m - L*RHO
        if xL < xlo or xL > xhi: continue
        q = dist[m]
        if q<=0: continue
        logC = logC_from_q(L,m,q)
        logPi = -xL*LOGUC + math.log(V_asc(xL))
        # M_L = C L^{3/2}/(mu^L Pi)  -> NORM
        M_L = math.exp(logC + 1.5*math.log(L) - L*LOGMU - logPi)
        # also ratio to NORM
        out.append({'L':L,'m':m,'xL':xL,'logC':logC,'M_L':M_L,'M_over_NORM':M_L/NORM,'q':q})
    return out

if __name__=='__main__':
    # choose L values: dense-ish log spaced
    Ls = [int(x) for x in np.geomspace(800, 120000, 42)]
    Ls = sorted(set(Ls))
    # add record-L cluster representatives for cross-check
    allrows=[]
    t0=time.time()
    for L in Ls:
        rows=run_L(L)
        allrows.extend(rows)
        print(f"L={L:7d}  pts={len(rows):2d}  M_L range {min(r['M_L'] for r in rows):.4f}..{max(r['M_L'] for r in rows):.4f}  ({time.time()-t0:.0f}s)", flush=True)
    with open('det_rate2_rows.json','w') as f:
        json.dump(allrows,f)
    print("total pts",len(allrows),"elapsed",time.time()-t0)
