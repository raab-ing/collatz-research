import numpy as np, math, sys
sys.path.insert(0,'scratch')
from fk_dp import dp_tilted, RHO

# g_L(zeta) = Z(L,w0)/C(L,w0), w0 = floor(L*rho + zeta*sqrt(L))  -> clearance ~ zeta*sqrt(L) (diffusive)
def gL(L, zeta):
    w0 = int(math.floor(L*RHO + zeta*math.sqrt(L)))
    if w0 < 1: return None
    logC, zr, zi, ls = dp_tilted(L, w0)
    return complex(zr, zi)

zetas = [0.6, 0.9, 1.2, 1.6, 2.0]
Ls    = [400, 700, 1100, 1700, 2600]
out = {}
for zeta in zetas:
    row=[]
    for L in Ls:
        g = gL(L,zeta)
        row.append(None if g is None else (g.real,g.imag))
    out[zeta]=row
    print(f"zeta={zeta}: " + "  ".join("None" if v is None else f"{v[0]:.4f}{v[1]:+.4f}i" for v in row))

# fit g_L(zeta) = g_inf + a(zeta)*L^{-1/2} + b(zeta)*L^{-1}
# use last 4 Ls
import numpy.linalg as la
print("\n=== eps(zeta) = coefficient of L^{-1/2} ===")
for zeta in zetas:
    xs=[]; ys=[]
    for i,L in enumerate(Ls):
        v=out[zeta][i]
        if v is None: continue
        xs.append([L**-0.5, L**-1.0]); ys.append(v[0])
    if len(xs)>=3:
        xs=np.array(xs); ys=np.array(ys)
        # least squares for real part
        coef,_,_,_ = la.lstsq(xs,ys,rcond=None)
        print(f"zeta={zeta}: g_inf~{coef[0]:.4f}  a(L^-1/2)={coef[1]:.4f}")
