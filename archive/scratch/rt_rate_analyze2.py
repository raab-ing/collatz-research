"""Careful rate analysis on rt_dp_out.json (L up to 32000).

Goal: determine whether R_t = q*t^1.5*sqrt(2pi sig2)/V_asc(yhat) has
relative remainder O(t^{-1/2}) (skewness) or O(t^{-1}) (cancelled).

Method: moving-average over quasi-period + power-law fits; also Fourier
regressors in {t*rho}; also B*t/V_asc(yhat) convergence.
"""
import json, math, numpy as np

SIG2 = (math.log(2)/math.log(3))*(1-math.log(2)/math.log(3))
RHO = math.log(2)/math.log(3)
_va = np.load('V_renewal_grid.npy'); _VAX=_va[0]; _VAV=_va[1]
def V_asc(x): return float(np.interp(x,_VAX,_VAV))

def series(res,y):
    sub=sorted([r for r in res if abs(r[1]-y)<1e-9],key=lambda r:r[0])
    t=np.array([r[0] for r in sub],float)
    R=np.array([r[6] for r in sub])
    BtV=np.array([r[7]/V_asc(r[2]) for r in sub])   # B*t / V_asc(yhat)
    yhat=np.array([r[2] for r in sub])
    Phi=np.array([complex(r[9],r[10]) for r in sub])
    return t,R,BtV,yhat,Phi

def movavg(y,w):
    n=len(y); out=np.zeros(n)
    for i in range(n):
        a=max(0,i-w); b=min(n,i+w+1); out[i]=y[a:b].mean()
    return out

def fit(t,y,powers,extra=None):
    cols=[t**(-p) for p in powers]
    if extra is not None: cols+=extra
    cols.append(np.ones_like(t))
    X=np.column_stack(cols)
    c,_,_,_=np.linalg.lstsq(X,y,rcond=None)
    rms=float(np.sqrt(np.mean((y-X@c)**2)))
    return c,rms

def fourier_u(t,K=3):
    u=(t*RHO)%1.0
    cols=[]
    for k in range(1,K+1):
        cols.append(np.cos(2*np.pi*k*u)); cols.append(np.sin(2*np.pi*k*u))
    return cols

if __name__=='__main__':
    res=json.load(open('rt_dp_out.json'))
    ys=sorted(set(r[1] for r in res))
    for y in ys:
        t,R,BtV,yhat,Phi=series(res,y)
        if len(t)<10: continue
        print(f'=== y={y} n={len(t)} ===')
        # restrict to t>=4000 for asymptotics, smooth with window 2
        m=t>=4000
        tt,RR=t[m],R[m]
        Rs=movavg(RR,2)
        # model A: c0 + c1 t^-1/2 + c2 t^-1
        c,rms=fit(tt,Rs,[0.5,1.0]); print(f'  [1/2,1] rms={rms:.6f} c_1/2={c[0]:+.4f} c_1={c[1]:+.4f} c0={c[2]:.5f}')
        c,rms=fit(tt,Rs,[1.0]);       print(f'  [1]     rms={rms:.6f} c_1={c[0]:+.4f} c0={c[1]:.5f}')
        c,rms=fit(tt,Rs,[1.0,1.5]);   print(f'  [1,1.5] rms={rms:.6f} c_1={c[0]:+.4f} c_1.5={c[1]:+.4f} c0={c[2]:.5f}')
        c,rms=fit(tt,Rs,[0.5,1.0,1.5]);print(f'  [.5,1,1.5] rms={rms:.6f} c.5={c[0]:+.4f} c1={c[1]:+.4f} c1.5={c[2]:+.4f} c0={c[3]:.5f}')
        # with fourier regressors on unsmoothed
        c,rms=fit(tt,RR,[0.5,1.0],extra=fourier_u(tt,3))
        print(f'  [1/2,1]+F3 rms={rms:.6f} c_1/2={c[0]:+.4f} c_1={c[1]:+.4f} c0={c[2]:.5f}')
        c,rms=fit(tt,RR,[1.0],extra=fourier_u(tt,3))
        print(f'  [1]+F3     rms={rms:.6f} c_1={c[0]:+.4f} c0={c[1]:.5f}')
        # B*t/V_asc rate
        Bt=m and BtV[m]
        c,rms=fit(tt,Bt,[1.0]); print(f'  B*t/Vasc [1] rms={rms:.5f} c1={c[0]:+.4f} c0={c[1]:.5f}')
