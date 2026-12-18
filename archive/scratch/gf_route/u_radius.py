"""Verify z0(u)=1/mu(u): P_L(u)=sum_w C(L,w) u^w ~ C(u) mu(u)^L L^{-3/2}.

DP normalized by mu^t: dp[w]=C(t,w)/mu^t.  S_L(u)=sum_w dp[w] u^w.
Then P_L(u)=mu^L S_L(u), so S_L(u) ~ C(u) (mu(u)/mu)^L L^{-3/2}.
Check growth rate of S_L(u) vs predicted (mu(u)/mu):
  u<u_c: mu(u)/mu = u^rho ;  u>u_c: mu(u)/mu = (1+u)/mu.
"""
import math
import numpy as np

rho=math.log(2)/math.log(3); alpha=math.log2(3.0)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho); mu=2.0**H2
u_c=rho/(1-rho); inv_mu=1.0/mu
def minw(t): return int(math.floor(t*rho))+1

MAXL=1200
us=[0.5,1.0,1.5,1.7,1.7095,2.0,3.0]
S={u:[] for u in us}
dp={0:1.0}
for t in range(1,MAXL+1):
    mw=minw(t); nd={}
    for w,c in dp.items():
        if w>=mw: nd[w]=nd.get(w,0.0)+c
        nw=w+1
        if nw>=mw: nd[nw]=nd.get(nw,0.0)+c
    for w in nd: nd[w]*=inv_mu
    dp=nd
    if t%50==0 or t>MAXL-3:
        for u in us:
            S[u].append(sum(c*(u**w) for w,c in dp.items()))
# S[u] has entries at t=50,100,...,MAXL  -> index i -> t=50*(i+1)
print('t     ' + '  '.join(f'u={u:<7}' for u in us))
for i,t in enumerate(range(50,MAXL+1,50)):
    row=' '.join(f'{S[u][i]:9.3e}' for u in us)
    print(f'{t:5d} {row}')

# growth rate estimate for last window
def M_theory(u):
    # max_{x>rho}[h(x)+x ln u]
    xs=np.linspace(rho+1e-7,0.999999,400000)
    h=-xs*np.log(xs)-(1-xs)*np.log(1-xs)
    return float(np.max(h+xs*math.log(u)))
print('\ngrowth-rate check: S_L(u) ~ (mu(u)/mu)^L L^-3/2')
for u in us:
    # ratio S(t2)/S(t1) over last window -> (mu(u)/mu)^(dt) * (t ratio)^-1.5
    i1,i2=len(S[u])-3,len(S[u])-1
    t1,t2=50*(i1+1),50*(i2+1)
    r=(S[u][i2]/S[u][i1])**(1/(t2-t1))
    pred=math.exp(M_theory(u))/mu
    print(f'u={u:7.4f}: measured growth/step={r:.6f}  predicted mu(u)/mu={pred:.6f}')
