import numpy as np, math, sys
from g_zeta_dp import dp, RHO, SIG, SIG2

# g_n(zeta) for fixed zeta across n; fit g_n = g_inf + a*n^{-1/2} + b*n^{-1}
def g_at(n,zeta):
    P,Pr,Pi=dp(n)
    z=zeta*SIG*math.sqrt(n); jn=int(round(n*RHO+z))
    if jn<0 or jn>n: return None
    qn=P[n,jn]
    if qn<=0: return None
    return complex(Pr[n,jn],Pi[n,jn])/qn

zetas=[0.75,1.0,1.25,1.5]
Ns=[400,800,1600,3200]
print("g_n(zeta) convergence:")
G={}
for zeta in zetas:
    G[zeta]=[]
    for n in Ns:
        g=g_at(n,zeta)
        G[zeta].append(g)
        print("  zeta=%.2f n=%4d  g=% .5f%+.5fi"%(zeta,n,g.real if g else 0,g.imag if g else 0))
    print()

# fit g_n = ginf + a n^-1/2 + b n^-1  (least squares over Ns)
print("=== fit g_n = ginf + a/sqrt(n) + b/n ===")
for zeta in zetas:
    gs=G[zeta]
    if any(g is None for g in gs): continue
    A=[]; 
    for n,g in zip(Ns,gs):
        A.append([1.0, n**-0.5, 1.0/n])
    A=np.array(A); 
    for comp in [0,1]:
        yv=np.array([g.real if comp==0 else g.imag for g in gs])
        coef,res,_,_=np.linalg.lstsq(A,yv,rcond=None)
        ginf,a,b=coef
        # residual rms
        pred=A@coef; rms=np.sqrt(np.mean((pred-yv)**2))
        print("  zeta=%.2f %s: ginf=%.5f  a(n^-1/2)=%.5f  b(n^-1)=%.5f  rms=%.2e"%(
            zeta,'re' if comp==0 else 'im',ginf,a,b,rms))
