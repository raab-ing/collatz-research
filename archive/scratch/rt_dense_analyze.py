"""Analyze rt_dense_out.json — dense per-t pinned LLT + twist ratio.

Rows: (t, y, yhat, q, qt_re, qt_im, R, Bt, phi_re, phi_im)
  R   = q*t^1.5*sqrt(2pi sig2)/V_asc(yhat)
  Bt  = q/p_free * t          (bridge survival * t -> U(yhat))
  phi = qt/q                  (twist ratio -> Lambda(yhat))

We bin-average over quasi-period (moving window in t) then fit power laws.
Goal: is remainder O(t^-1) or O(t^-1/2)?  For BOTH R and Phi.
"""
import json, math, numpy as np

RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO)
_va=np.load('V_renewal_grid.npy'); _VAX=_va[0]; _VAV=_va[1]
def V_asc(x): return float(np.interp(x,_VAX,_VAV))

def get(res,y):
    sub=sorted([r for r in res if abs(r[1]-y)<1e-9],key=lambda r:r[0])
    t=np.array([r[0] for r in sub],float)
    R=np.array([r[6] for r in sub])
    Bt=np.array([r[7] for r in sub])
    yh=np.array([r[2] for r in sub])
    phi=np.array([complex(r[8],r[9]) for r in sub])
    return t,R,Bt,yh,phi

def movavg(y,w):
    n=len(y); c=np.cumsum(np.concatenate([[0],y])); out=np.zeros(n)
    for i in range(n):
        a=max(0,i-w); b=min(n,i+w+1); out[i]=(c[b]-c[a])/(b-a)
    return out

def fit(t,y,powers):
    X=np.column_stack([t**(-p) for p in powers]+[np.ones_like(t)])
    c,_,_,_=np.linalg.lstsq(X,y,rcond=None)
    rms=float(np.sqrt(np.mean((y-X@c)**2)))
    return c,rms

def report(name,t,y,pows):
    for p in pows:
        c,rms=fit(t,y,p)
        desc=' + '.join(f'{ci:+.4g}*t^-{pp}' for ci,pp in zip(c[:-1],p))
        print(f'    {name} [{desc} + {c[-1]:.6g}] rms={rms:.3g}')

if __name__=='__main__':
    res=json.load(open('rt_dense_out.json'))
    ys=sorted(set(r[1] for r in res))
    for y in ys:
        t,R,Bt,yh,phi=get(res,y)
        m=t>=6000
        tt,RR,BB,PP=t[m],R[m],Bt[m],phi[m]
        # smooth over ~quasi period: window ~ 800/50=16 pts -> use w=8 (400 time units)
        Rs=movavg(RR,8); Bs=movavg(BB,8)
        # Phi: fit real & imag separately to Lambda + c/t (+ c/sqrt t)
        Pre=movavg(PP.real,8); Pim=movavg(PP.imag,8)
        print(f'=== y={y} n={len(tt)} t=[{tt.min()},{tt.max()}] ===')
        report('R',tt,Rs,[[1.0],[0.5],[0.5,1.0],[1.0,1.5]])
        report('Bt/V',tt,Bs/np.array([V_asc(v) for v in yh[m]]),[[1.0],[0.5],[0.5,1.0]])
        report('phi.re',tt,Pre,[[1.0],[0.5],[0.5,1.0]])
        report('phi.im',tt,Pim,[[1.0],[0.5],[0.5,1.0]])
