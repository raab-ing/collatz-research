import sys, math
sys.path.insert(0,'scratch')
from fk_dp import dp_tilted, RHO
# g_m(zeta) at DIFFUSIVE zeta: measure n^{-1/2} convergence coefficient g^{(1)}(zeta)
# g_L(w0)=Z/C; for diffusive S_L=z~sqrt(L), w0 = L*rho + z, zeta=z/(sigma*sqrt(L))
# sigma=sqrt(rho(1-rho)); pick zeta values, compute g at several L, fit g=g0+a/sqrt(L)+b/L
import numpy as np
sig=math.sqrt(RHO*(1-RHO))
def gval(L,zeta):
    z=zeta*sig*math.sqrt(L)
    w0=int(round(L*RHO+z))
    S=w0-L*RHO
    zeta_eff=S/(sig*math.sqrt(L))
    logC,zre,zim,ls=dp_tilted(L,w0)
    return complex(zre,zim),zeta_eff
for zeta_t in [0.7,1.0,1.3]:
    Ls=[400,800,1600,3200]
    gs=[];ze=[]
    for L in Ls:
        g,zeff=gval(L,zeta_t); gs.append(g);ze.append(zeff)
    gs=np.array(gs); Ls=np.array(Ls,float)
    X=np.column_stack([np.ones(len(Ls)),Ls**-0.5,Ls**-1.0])
    c,_,_,_=np.linalg.lstsq(X,gs,rcond=None)
    print(f'zeta~{zeta_t}: g0={c[0]:.4f}  g1(n^-1/2)={c[1]:.4f}  resid={np.max(np.abs(gs-X@c)):.2e}  zeta_eff={ze[-1]:.3f}')
