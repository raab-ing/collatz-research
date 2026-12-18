import numpy as np, math
rho=math.log(2)/math.log(3)
N=30000
dp=np.zeros(N+2); dp[0]=1.0
# P(tau>n): w-walk {0,+1} p=rho, boundary w>t*rho
surv=np.empty(N)
for t in range(1,N+1):
    thr=t*rho
    nd=np.zeros(N+2)
    widx=np.arange(N+2)
    nd += dp*(1-rho)*(widx>thr)      # stay
    nd[1:] += dp[:-1]*rho            # up
    nd[widx<=thr]=0
    dp=nd; surv[t-1]=dp.sum()
ns=np.arange(1,N+1)
ps=surv*np.sqrt(ns)
# estimate limit c and error envelope
c=ps[-5000:].mean()
err=np.abs(ps-c)
# fit err ~ n^{-delta} on log-log, various ranges
for lo,hi in [(1000,5000),(5000,15000),(15000,30000)]:
    m=(ns>=lo)&(ns<=hi)
    sl,ic=np.polyfit(np.log(ns[m]),np.log(err[m]+1e-12),1)
    print(f'n[{lo},{hi}]: err~n^{sl:.3f}  (delta={-sl:.3f}), c={c:.6f}')
# also P(tau>n)*sqrt(n) drift: fit ps = c + a*n^{-delta}
for d in [0.5,1.0]:
    x=ns**(-d)
    X=np.column_stack([np.ones(N),x])
    cf,_,_,_=np.linalg.lstsq(X,ps,rcond=None)
    pred=X@cf; r=np.max(np.abs(ps-pred))
    print(f'fit c+a*n^-{d}: c={cf[0]:.6f} a={cf[1]:.4f} maxres={r:.2e}')
