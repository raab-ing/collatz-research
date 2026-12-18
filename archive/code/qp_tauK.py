# -*- coding: utf-8 -*-
"""qp_tauK.py — A1 measurement: contraction rate tau_K vs depth truncation K.

Two orbits driven by the SAME phase sequence; orbit B = converged state +
small mass perturbation.  Measure |zA0 - zB0| (boundary observable) AND the
projective profile distance, vs event time, at several K.

P1 question (RENORMALIZATION_PROGRAM attack-order A1): does the per-block
contraction rate tau_K -> 1 as K -> infinity (no uniform spectral gap,
pulled-front signature)?  If the slow mode is algebraic ~n^{-p(K)} with p(K)
decreasing in K, or exponential rate ->0, that confirms no uniform gap.
"""
import numpy as np, sys
from event_cocycle import event_step, gap_of, ALPHA
def adv(th):
    x=ALPHA*th; x=(x+(2-ALPHA))%1.0; return x/ALPHA

def run(K,BURN,NEV,EPS=1e-7):
    C=np.zeros(K+1);Mc=np.zeros(K+1,dtype=complex);C[0]=1.0;Mc[0]=1.0
    th=(1/ALPHA)*0.37
    for ev in range(BURN):
        th=adv(th);g=gap_of(th)
        C,Mc=event_step(C,Mc,th,g,K); s=C[0];C/=s;Mc/=s
    sC,sM=C.copy(),Mc.copy()
    rng=np.random.default_rng(0)
    CA,MA=sC.copy(),sM.copy()
    CB,MB=sC.copy(),sM+EPS*(rng.standard_normal(K+1)+1j*rng.standard_normal(K+1))
    rows=[]
    for ev in range(NEV):
        th=adv(th);g=gap_of(th)
        CA,MA=event_step(CA,MA,th,g,K); s=CA[0];CA/=s;MA/=s
        CB,MB=event_step(CB,MB,th,g,K); s=CB[0];CB/=s;MB/=s
        # boundary observable distance (count-normalized z0)
        dz0=abs(MA[0]/CA[0]-MB[0]/CB[0])
        # projective profile distance (unit-norm)
        pA=MA/np.linalg.norm(MA); pB=MB/np.linalg.norm(MB)
        dproj=np.sqrt(max(0.0,2-2*abs(np.vdot(pA,pB))))
        if ev%(NEV//40)==0 or ev==NEV-1:
            rows.append((ev,dz0,dproj))
    return rows

for K in [int(a) for a in sys.argv[1:]] or [150,300,600]:
    BURN=120000 if K<=300 else 200000
    NEV=30000
    print(f'=== K={K} ===')
    rows=run(K,BURN,NEV)
    for ev,dz0,dp in rows[::4]:
        print(f'  ev={ev:6d}  |dz0|={dz0:.3e}  dproj={dp:.3e}')
    # fit algebraic exponent for dz0 in clean regime
    evs=np.array([r[0] for r in rows]);d=np.array([r[1] for r in rows])
    m=(evs>NEV*0.5)&(d>0)
    if m.sum()>5:
        A=np.vstack([np.log(evs[m]),np.ones(m.sum())]).T
        s,i=np.linalg.lstsq(A,np.log(d[m]),rcond=None)[0]
        # also exp fit
        B=np.vstack([evs[m],np.ones(m.sum())]).T
        se,ie=np.linalg.lstsq(B,np.log(d[m]),rcond=None)[0]
        print(f'  dz0: algebraic slope {s:.3f}   exp rate {-se:.2e}/ev')
