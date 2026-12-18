import sys, math
sys.path.insert(0,'scratch')
from fk_dp import dp_tilted, RHO
import numpy as np
sig=math.sqrt(RHO*(1-RHO))
def gval(L,zeta):
    z=zeta*sig*math.sqrt(L); w0=int(round(L*RHO+z))
    logC,zre,zim,ls=dp_tilted(L,w0); return complex(zre,zim)
def fit_g1(zeta):
    Ls=np.array([300,600,1200,2400],float)
    gs=np.array([gval(int(L),zeta) for L in Ls])
    X=np.column_stack([np.ones(len(Ls)),Ls**-0.5,Ls**-1.0])
    c,_,_,_=np.linalg.lstsq(X,gs,rcond=None)
    return c[0],c[1]  # g0, g^{(1)}
print('zeta   g0              g1(=g0*eps1)      eps1=g1/g0')
for zeta in [0.3,0.5,0.7,0.9,1.1,1.3,1.5]:
    g0,g1=fit_g1(zeta)
    eps=g1/g0 if abs(g0)>1e-9 else complex('nan')
    print(f'{zeta:4.1f}  {g0.real:+.4f}{g0.imag:+.4f}i  {g1.real:+.4f}{g1.imag:+.4f}i   {eps.real:+.4f}{eps.imag:+.4f}i')
