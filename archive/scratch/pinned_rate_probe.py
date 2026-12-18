import math, numpy as np, os, sys
sys.path.insert(0,'scratch')
from killed_pinned_dp import run_dp, V_desc, V_asc, RHO

# For start x=0, endpoint clearance y~target: J = round(n*rho + y) gives S_n=J-n*rho~y
# q_n(0,J)=dist[J]; M_n = q_n * n^1.5 / V_asc(y_actual)
# Track M_n vs n at fixed target y, fit M_n = M_inf + a/n + b/sqrt(n)
def probe(y0, nvals):
    out=[]
    for n in nvals:
        rows,surv,dist=run_dp(n,RHO,0.0)
        J=int(round(n*RHO+y0))
        y=J-n*RHO   # actual clearance S_n (x=0)
        q=dist[J]
        if q<=0: continue
        M=q*(n**1.5)/V_asc(y)
        out.append((n,y,M))
    return out

if __name__=='__main__':
    nvals=[800,1600,3200,6400]
    for y0 in [0.7, 2.0, 4.0]:
        print('=== target y0=%.1f ==='%y0)
        res=probe(y0,nvals)
        for n,y,M in res:
            print('  n=%5d y=%+.3f  M_n=%.5f'%(n,y,M))
        # fit M = Minf + a/n + b/sqrt(n) using last 3 points (least squares)
        if len(res)>=3:
            ns=np.array([r[0] for r in res[-3:]],float)
            Ms=np.array([r[2] for r in res[-3:]],float)
            ys=np.array([1/ns,1/np.sqrt(ns),np.ones(3)])
            # solve Minf + a/n + b/sqrt(n): use columns [1/n, 1/sqrt(n), 1]
            A=np.vstack([1/ns,1/np.sqrt(ns),np.ones(3)]).T
            coef,_,_,_=np.linalg.lstsq(A,Ms,rcond=None)
            print('    fit: Minf=%.5f  a/n coef=%.4f  b/sqrt(n) coef=%.4f'%(coef[2],coef[0],coef[1]))
