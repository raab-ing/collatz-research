"""Analyze rt_dp_out.json: fit R_t = q*t^1.5*sqrt(2pi sig2)/V_asc(yhat)
to models c0 + c1 t^{-1/2} + c2 t^{-1} (+ quasi-periodic handled by
averaging / robust fit).  Also B*t -> V_asc check, and Phi rate.
"""
import json, math, numpy as np

SIG2 = (math.log(2)/math.log(3))*(1-math.log(2)/math.log(3))

def load(fn='rt_dp_out.json'):
    return json.load(open(fn))

def series(res, y):
    sub=[r for r in res if abs(r[1]-y)<1e-9]
    sub.sort(key=lambda r:r[0])
    t=np.array([r[0] for r in sub],float)
    R=np.array([r[6] for r in sub])
    Bt=np.array([r[7] for r in sub])
    yhat=np.array([r[2] for r in sub])
    Phi=np.array([complex(r[9],r[10]) for r in sub])
    return t,R,Bt,yhat,Phi

def fit_power(t,y,powers):
    """least squares y ~ sum c_j t^{-p_j}"""
    X=np.column_stack([t**(-p) for p in powers]+[np.ones_like(t)])
    coef,res,rank,sv=np.linalg.lstsq(X,y,rcond=None)
    pred=X@coef
    rms=float(np.sqrt(np.mean((y-pred)**2)))
    return coef,rms

if __name__=='__main__':
    res=load()
    ys=sorted(set(r[1] for r in res))
    for y in ys:
        t,R,Bt,yhat,Phi=series(res,y)
        if len(t)<6: continue
        # Use upper half (large t) to reduce transient; fit several models
        m=t>=t.max()/3
        tt,RR=t[m],R[m]
        print(f'=== y={y}  n={len(t)} t range {t.min()}..{t.max()} ===')
        for powers in ([1.0],[0.5],[0.5,1.0],[1.0,1.5],[0.5,1.0,1.5]):
            c,rms=fit_power(tt,RR,powers)
            desc=' + '.join(f'{ci:.4g} t^-{p}' for ci,p in zip(c[:-1],powers))
            print(f'   fit [{desc} + {c[-1]:.5f}]  rms={rms:.5f}')
        # also full-range fit
        c,rms=fit_power(t,R,[0.5,1.0])
        print(f'   FULL [0.5,1.0] rms={rms:.5f}  c1={c[0]:.4g} c2={c[1]:.4g} c0={c[2]:.5f}')
