import sys, math, cmath
sys.path.insert(0,'.')
from fk_dp import dp_tilted, RHO
import numpy as np

SIG2=RHO*(1-RHO)
sig = math.sqrt(SIG2)
print("RHO=%.10f SIG2=%.10f sig=%.6f"%(RHO,SIG2,sig))

# g(zeta) = E[F | tau>L, S_L = z], z = zeta*sig*sqrt(L)
# endpoint up-count w0 = L*RHO + z   (since S_L = j_L - L*RHO = z => j_L = L*RHO + z)
for L in [400, 900, 1600]:
    sqL = math.sqrt(L)
    row=[]
    for zeta in [-1.5,-1.0,-0.5,0.0,0.5,1.0,1.5]:
        z = zeta*sig*sqL
        w0 = int(round(L*RHO + z))
        if w0<1 or w0>L: 
            row.append((zeta,None)); continue
        logC,zre,zim,ls = dp_tilted(L,w0)
        g = complex(zre,zim)
        row.append((zeta,g))
    print("\nL=%d"%L)
    for zeta,g in row:
        if g is None: print("  zeta=%+.2f  w0 OOB"%zeta); continue
        print("  zeta=%+.2f  g=%.6f%+.6fi  |g|=%.4f  arg=%.4f"%(zeta,g.real,g.imag,abs(g),cmath.phase(g)))
