"""routeA_basecase.py — reproduce BOTH induction base-case tables exactly.

Upper bound (routeA_upper_proof.md):  sup_{L<=210, 0<y<=8.4} c_{L,y} L^{3/2}/G(y)
Lower bound (routeA_lower_proof.md):  inf_{L in [2000,4000), 0<y<=8.4} c_{L,y} L^{3/2}/G(y)

c_{L,y} = D[L][w]/mu^L with w = round(L*rho + y) is the EXACT killed count
(same DP as lower_rigorous.py).  G(y) = Vasc(y) * u_c^{-y} from
slc_Vasc_fine.npz (V_asc = increasing renewal function, V>=1).

Run from repo root:  python scratch/routeA_basecase.py
"""
import numpy as np, math, time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
rho = 1.0/math.log2(3.0); u_c = rho/(1-rho)
H2 = -(rho*math.log2(rho)+(1-rho)*math.log2(1-rho)); mu = 2.0**H2
invmu = 1.0/mu

dd = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slc_Vasc_fine.npz'))
xs = dd['xs']; U = dd['U']; dx = dd['dx'].item()
def Vasc(y):
    if y <= 0: return 0.0
    i = int(y/dx); i = min(max(i,0), len(U)-2); f = (y-xs[i])/dx
    return float(U[i]*(1-f)+U[i+1]*f)
def G(y): return Vasc(y)*u_c**(-y) if y > 0 else 0.0

LMAX = 4000
t0 = time.time()
D = [None]*(LMAX+1); D[0] = np.array([1.0])
for j in range(1, LMAX+1):
    prev = D[j-1]; nC = np.zeros(j+1)
    nC[0:j] = invmu*prev[0:j]; nC[1:j+1] += invmu*prev[0:j]
    bnd = int(math.floor(j*rho))+1
    if bnd <= j: nC[:bnd] = 0.0
    D[j] = nC
print('D table to %d in %.1fs' % (LMAX, time.time()-t0))

def scan(Lrange, ymin=0.05, ymax=8.4):
    """return (inf, sup, argmin, argsup) of c*L^1.5/G over grid."""
    infv, supv, ai, asu = 1e18, -1e18, None, None
    for L in Lrange:
        base = L*rho; dL = D[L]; L15 = L**1.5
        for w in range(len(dL)):
            y = w - base
            if y <= ymin or y > ymax: continue
            c = dL[w]
            if c <= 0: continue
            g = G(y)
            if g <= 0: continue
            r = c*L15/g
            if r < infv: infv, ai = r, (L, round(y,3))
            if r > supv: supv, asu = r, (L, round(y,3))
    return infv, supv, ai, asu

# ---- UPPER bound base: L <= 210 ----
infU, supU, aiU, asU = scan(range(1, 211))
print('UPPER base  L in [1,210]:   sup c L^1.5/G = %.4f  at %s  (need M >= sup)' % (supU, asU))

# ---- LOWER bound base: L in [2000,4000) ----
infL, supL, aiL, asL = scan(range(2000, 4000))
print('LOWER base  L in [2000,4000): inf c L^1.5/G = %.4f  at %s  (need m <= inf)' % (infL, aiL))
print('   (sup in same range = %.4f at %s)' % (supL, asL))

# ---- induction closure constants (from lower_rigorous.py run) ----
print()
print('Feasibility: upper needs M >= %.4f (proof uses M=2, induction sup 1.15);'
      % supU)
print('             lower needs m in [0.548, %.4f]  ->  m=0.65 OK: %s'
      % (infL, 0.548 <= 0.65 <= infL))
