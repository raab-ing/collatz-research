"""Killed-walk pinned probabilities — diffusive local bound & bridge survival.

Walk: j_t ~ Bin(t,rho) up-count, S_t = j_t - t*rho (zero-mean two-valued walk,
steps {-(rho) w.p. 1-rho, +(1-rho) w.p. rho}, var sig2=rho(1-rho)).
"Start at height x": survival iff j_t >= floor(t*rho - x)+1 for all t<=n
(equivalently S_t > -x; walk effectively starts at height x, killed at <=0).
"End at height y": S_n = y  <=>  j_n = y - x + n*rho ... we parametrize by
integer j_n = J and report y = J - n*rho + x  (the walk's height above its
start-x level is S_n = J - n*rho; endpoint clearance y = S_n).

We compute the killed pinned probability
    q_n(x,J) = P( j_t >= b_t(x) for t<=n , j_n = J )
by DP, and the free pinned prob  p_free(J) = binom(n,J) rho^J (1-rho)^{n-J}.

Checks (the "reflection lemma" evidence):
  (A) marginal survival  P_x(tau>n) ~ V_desc(x) c n^{-1/2}
  (B) pinned bound       q_n(x,J) ~ V_desc(x) V_asc(y) * n^{-3/2} * G
      for y=O(1):        q_n * n^{3/2} / (V_desc(x) V_asc(y)) ~ const
      for y~sqrt(n):     q_n * n^{3/2} / (V_desc(x) * y * exp(-y^2/(2 n sig2))) ~ const
  (C) bridge survival    b_surv = q_n/p_free ~ V_desc(x) V_asc(y)/n  (y=O(1))
                          ~ V_desc(x) * y / n                        (y~sqrt(n))
"""
import math, numpy as np, sys
from numba import njit

RHO = 1.0/math.log2(3.0)
SIG2 = RHO*(1.0-RHO)

def logC(n,k):
    return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)

def run_dp(nmax, rho, x):
    """Killed DP; returns (dict t->dist row at checkpoints, survival dict)."""
    CHK=[200,400,800,1600,3200,6400]
    CHK=[t for t in CHK if t<=nmax]
    dist=np.zeros(nmax+2); dist[0]=1.0
    rows={}; surv={}; ci=0
    for t in range(1,nmax+1):
        nd=np.zeros(t+2)
        nd[0]=(1-rho)*dist[0]
        nd[1:t+1]=rho*dist[0:t]+(1-rho)*dist[1:t+1]
        b=int(math.floor(t*rho-x))+1
        if b>0: nd[:min(b,t+2)]=0.0
        dist=nd
        if ci<len(CHK) and t==CHK[ci]:
            rows[t]=dist.copy(); surv[t]=float(dist.sum()); ci+=1
    return rows,surv,dist

import os
_SCR = os.path.dirname(os.path.abspath(__file__))
def V_desc(x):
    z=np.load(os.path.join(_SCR,'V_desc_grid.npz')); return float(np.interp(x,z['xs'],z['U']))
def V_asc(x):
    v=np.load(os.path.join(_SCR,'V_renewal_grid.npy')); return float(np.interp(x,v[0],v[1]))
def free_prob(n,J,rho=RHO):
    if J<0 or J>n: return 0.0
    return math.exp(logC(n,J)+J*math.log(rho)+(n-J)*math.log(1-rho))

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'all'
    n=2000
    if mode in ('all','surv'):
        print('=== (A) marginal survival P_x(tau>n)*sqrt(n)/V_desc(x) -> c=%.5f ==='%(math.exp(0.16802)/math.sqrt(math.pi)))
        for x in [0.0,0.5,1.0,2.0,4.0]:
            rows,surv,_=run_dp(3200,RHO,x)
            line='x=%4.1f: '%x
            for t in [400,800,1600,3200]:
                if t in surv: line+=' n%d=%.4f'%(t,surv[t]*math.sqrt(t)/V_desc(x))
            print(line)
    if mode in ('all','pinned'):
        print('\n=== (B) pinned bound, n=%d ==='%n)
        for x in [0.0,1.0,2.0]:
            rows,surv,dist=run_dp(n,RHO,x)
            base=n*RHO
            print(' x=%.1f  surv=%.5f  V_desc(x)=%.4f'%(x,surv.get(n,float(dist.sum())),V_desc(x)))
            # y=O(1): J = y - x + n*rho  => y = J - n*rho + x ; scan J near base - x
            print('   -- y=O(1): q_n*n^1.5/(V_desc(x)*V_asc(y)) --')
            for y in [0.5,1.0,1.5,2.0,3.0,4.0,6.0]:
                J=int(round(y-x+base))
                if J<0 or J>=len(dist): continue
                q=dist[J]
                if q<=0: continue
                val=q*(n**1.5)/(V_desc(x)*V_asc(y))
                print('     y=%5.2f J=%d q=%.4e  ratio=%.4f'%(y,J,q,val))
            # y~sqrt(n): J = y - x + n*rho ; y = J - n*rho + x
            print('   -- y~sqrt(n): q_n*n^1.5/(V_desc(x)*y*exp(-y^2/(2n sig2))) --')
            sig=math.sqrt(SIG2)
            for y in [0.3,0.6,1.0,1.5,2.0]:
                yy=y*math.sqrt(n)*sig
                J=int(round(yy-x+base))
                if J<0 or J>=len(dist): continue
                q=dist[J]
                if q<=0: continue
                g=math.exp(-yy*yy/(2*n*SIG2))
                val=q*(n**1.5)/(V_desc(x)*yy*g)
                print('     y=%5.2f*sig*sqrt(n)=%8.1f J=%d q=%.4e  ratio=%.4f'%(y,yy,J,q,val))
    if mode in ('all','bridge'):
        print('\n=== (C) bridge survival b_surv = q_n/p_free ===')
        n=1600; x=1.0
        rows,surv,dist=run_dp(n,RHO,x)
        base=n*RHO
        print(' x=%.1f'%x)
        print('   -- y=O(1): b_surv*n/(V_desc(x)*V_asc(y)) --')
        for y in [0.5,1.0,2.0,3.0,4.0,6.0]:
            J=int(round(y-x+base))
            if J<0 or J>=len(dist): continue
            q=dist[J]; pf=free_prob(n,J)
            if pf<=0: continue
            val=(q/pf)*n/(V_desc(x)*V_asc(y))
            print('     y=%5.2f J=%d b_surv=%.4e  ratio=%.4f'%(y,J,q/pf,val))
        print('   -- y~sqrt(n): b_surv*n/(V_desc(x)*y) --')
        sig=math.sqrt(SIG2)
        for y in [0.3,0.6,1.0,1.5,2.0]:
            yy=y*math.sqrt(n)*sig
            J=int(round(yy-x+base))
            if J<0 or J>=len(dist): continue
            q=dist[J]; pf=free_prob(n,J)
            if pf<=0: continue
            val=(q/pf)*n/(V_desc(x)*yy)
            print('     y=%5.2f*sig*sqrt(n)=%8.1f J=%d b_surv=%.4e  ratio=%.4f'%(y,yy,J,q/pf,val))
