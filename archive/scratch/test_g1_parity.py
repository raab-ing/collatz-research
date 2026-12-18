import sys, math
sys.path.insert(0,'scratch')
from fk_dp import dp_tilted, RHO
import numpy as np
sig=math.sqrt(RHO*(1-RHO))
def gval(L,zeta):
    z=zeta*sig*math.sqrt(L)
    w0=int(round(L*RHO+z))
    logC,zre,zim,ls=dp_tilted(L,w0)
    return complex(zre,zim)
def g1coef(zeta):
    Ls=[400,800,1600,3200]
    gs=np.array([gval(L,zeta) for L in Ls])
    Ls=np.array(Ls,float)
    X=np.column_stack([np.ones(len(Ls)),Ls**-0.5,Ls**-1.0])
    c,_,_,_=np.linalg.lstsq(X,gs,rcond=None)
    return c[0],c[1]  # g0, g^{(1)}
for zeta in [-1.3,-1.0,-0.7,0.7,1.0,1.3]:
    g0,g1=g1coef(zeta)
    print(f'zeta={zeta:+.1f}: g0={g0:.4f}  g1={g1:.4f}')
