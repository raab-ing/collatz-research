"""Check exponent of P_L(u)=sum_w C(L,w)u^w across regimes:
 u<u_c: expect P_L ~ mu(u)^L L^{-3/2}
 u=u_c: crossover (V~x tail divergence) -> L^{-1/2}-ish
 u>u_c: bulk/free -> P_L ~ (1+u)^L L^{-1/2}
Test P_L(u)/g(u)^L * L^{0.5} and *L^{1.5} convergence.
"""
import math
rho=math.log(2)/math.log(3); alpha=math.log2(3.0)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho); mu=2.0**H2
u_c=rho/(1-rho)
def minw(t): return int(math.floor(t*rho))+1
def gfun(u): return mu*(u**rho) if u<=u_c else 1.0+u

MAXL=1500
for u in [1.0,1.3,1.5,u_c,1.8,2.0,3.0]:
    g=gfun(u); invg=1.0/g
    dp={0:1.0}; vals=[]
    for t in range(1,MAXL+1):
        mw=minw(t); nd={}
        for w,c in dp.items():
            if w>=mw: nd[w]=nd.get(w,0.0)+c
            nw=w+1
            if nw>=mw: nd[nw]=nd.get(nw,0.0)+c*u
        for w in nd: nd[w]*=invg
        dp=nd
        if t in (300,600,900,1200,1500):
            P=sum(dp.values())
            vals.append((t,P*(t**0.5),P*(t**1.5)))
    print(f'u={u:.4f} g={g:.4f}:')
    for t,v05,v15 in vals:
        print(f'   t={t}: P*g^-t*L^.5={v05:.4f}   P*g^-t*L^1.5={v15:.4f}')
