"""P_L(u) = sum_w C(L,w) u^w via weighted DP: q_t[w] = q_{t-1}[w] + u q_{t-1}[w-1],
killed at boundary w_t > t rho.  Normalize by predicted mu(u) each step.
Then P_L(u)/mu(u)^L = sum_w q_L[w] ~ C(u) L^{-3/2} -> check L^1.5 * sum -> const.
"""
import math
import numpy as np

rho=math.log(2)/math.log(3); alpha=math.log2(3.0)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho); mu=2.0**H2
u_c=rho/(1-rho)
def minw(t): return int(math.floor(t*rho))+1

def mu_theory(u):
    if u<=u_c: return mu*(u**rho)
    return 1.0+u

MAXL=1500
us=[0.5,1.0,1.5,1.7,u_c,2.0,3.0,5.0]
res={u:[] for u in us}
for u in us:
    g=mu_theory(u); invg=1.0/g
    dp={0:1.0}
    for t in range(1,MAXL+1):
        mw=minw(t); nd={}
        for w,c in dp.items():
            if w>=mw: nd[w]=nd.get(w,0.0)+c
            nw=w+1
            if nw>=mw: nd[nw]=nd.get(nw,0.0)+c*u
        for w in nd: nd[w]*=invg
        dp=nd
        if t%300==0 or t==MAXL:
            res[u].append((t, sum(dp.values())*(t**1.5)))
    print(f'u={u:.4f} g={g:.6f}: ' + '  '.join(f't={t}:{v:.4f}' for t,v in res[u]))
