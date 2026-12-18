"""Verify the last-step renewal recursion and extract A(y),B(y).

Walk: j_t~Bin(t,rho) up-count, killed if j_t < b_t=floor(t*rho-x)+1, x=0.
q_n(J)=P(survive to n, j_n=J).  Clearance y=J-n*rho+x.
Asymptotic (y=O(1)): q_n(y) ~ A(y) n^{-3/2} + B(y) n^{-5/2}.
Recursion (exact): q_n(J)=(1-rho)q_{n-1}(J)+rho*q_{n-1}(J-1) for J>=b_n.
In clearance coords this gives renewal eqs:
  A(y)=(1-rho)A(y+rho)+rho*A(y+rho-1)         [leading]
  B(y)=(1-rho)B(y+rho)+rho*B(y+rho-1)+(3/2)A(y)  [O(1/n) coeff]
"""
import math, numpy as np
from numba import njit
RHO=1.0/math.log2(3.0)

@njit(cache=True)
def dp_rows(nmax,rho,x):
    # returns dist rows at every n (nmax x (nmax+2)) too big; store every step? use list
    rows=[]
    dist=np.zeros(2); dist[0]=1.0  # j_0=0
    rows.append(dist.copy())
    for t in range(1,nmax+1):
        nd=np.zeros(t+2)
        nd[0]=(1-rho)*dist[0]
        nd[1:t+1]=rho*dist[0:t]+(1-rho)*dist[1:t+1]
        b=int(math.floor(t*rho-x))+1
        if b>0: nd[:min(b,t+2)]=0.0
        dist=nd; rows.append(dist.copy())
    return rows

# Instead of storing all rows (memory), recompute and capture q_n(y) on y-grid for n in range.
# y=J-n*rho+x. For fixed y-grid, J=y-x+n*rho must be ~integer; we take nearest J and interp.
def profile(rows,n,x,ygrid):
    dist=rows[n]; base=n*RHO
    ys=base*-1.0  # placeholder
    # clearance y = J - n*rho + x  => J = y - x + n*rho
    vals=np.full(len(ygrid),np.nan)
    for i,y in enumerate(ygrid):
        J=int(round(y-x+base))
        if 0<=J<len(dist): vals[i]=dist[J]
    return vals,ygrid

if __name__=='__main__':
    x=0.0; nmax=2600
    rows=dp_rows(nmax,RHO,x)
    ygrid=np.arange(0.2,4.0,0.1)
    # collect q_n(y)*n^{1.5} = A(y)+B(y)/n+... for n in [1800..2600]
    ns=list(range(1800,2601,25))
    M=np.zeros((len(ns),len(ygrid)))
    for ii,n in enumerate(ns):
        dist=rows[n]; base=n*RHO
        for i,y in enumerate(ygrid):
            J=int(round(y-x+base))
            if 0<=J<len(dist): M[ii,i]=dist[J]*(n**1.5)
    # fit M = A + B/n (+C/n^2) per y
    invn=1.0/np.array(ns,float)
    A=np.zeros(len(ygrid));B=np.zeros(len(ygrid));res=np.zeros(len(ygrid))
    for i in range(len(ygrid)):
        # fit A + B*invn + C*invn^2
        Amat=np.vstack([np.ones(len(ns)),invn,invn**2]).T
        coef,_,_,_=np.linalg.lstsq(Amat,M[:,i],rcond=None)
        A[i],B[i]=coef[0],coef[1]
        res[i]=np.sqrt(((M[:,i]-Amat@coef)**2).mean())
    # print A,B and residual; check B-(1-rho)B(y+rho)-rho B(y+rho-1) =? (3/2)A(y)
    print(' y      A(y)      B(y)      resid    B-TB      (3/2)A')
    for i,y in enumerate(ygrid):
        # interpolate B,A at y+rho, y+rho-1
        def interp(arr,yy): return float(np.interp(yy,ygrid,arr))
        TB=(1-RHO)*interp(B,y+RHO)+RHO*interp(B,y+RHO-1)
        lhs=B[i]-TB; rhs=1.5*A[i]
        print('%.2f  %8.4f %9.4f  %.2e   %8.4f  %8.4f  ratio=%.3f'%(y,A[i],B[i],res[i],lhs,rhs,lhs/rhs if abs(rhs)>1e-9 else float('nan')))
