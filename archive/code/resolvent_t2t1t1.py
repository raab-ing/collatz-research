# Resolvent computation for [T2,T1,T1] — validates the full reduction chain:
#   M = W + Y0 V^T  (rank-one collapse, telescoping theorem)
#   V^T W^p Y0 = -1  -> denominator = pure pole 1/(1-z)
#   W Y0 = Y0 exactly -> [G Y0]_1 = (2/3)/(1-z), pole cancels (1-z) prefactor
#   => b_p = (M^p e1)_1 = (W^p)_{1,1} + (2/3) sum_j V_j (W^{p-1})_{j,1}
#   => B(z) = G(1,1;z) + (2z/3) sum_j V_j G(j,1;z),  G=(I-zW)^-1
# Numerical result: s^1 coefficient = 0 (p^{-3/2} cancels),
#   s^3 coefficient = -20.955673 -> amplitude ~ -8.867 p^{-5/2}.
import numpy as np

def S2(a):
    n = len(a); out = np.zeros(n); out[0] = 2*a[0]+a[1]
    out[1:-1] = 2*a[1:-1]+a[2:]+a[:-2]; out[-1] = 2*a[-1]+a[-2]
    return out

def S1(a):
    n = len(a); out = np.zeros(n); out[:-1] = a[:-1]+a[1:]; out[-1] = a[-1]
    return out

def Wop(a):
    return (27/256)*S1(S1(S2(a)))          # W for [T2,T1,T1]

# ---- orbit profiles and V (rank-1 extraction) ----
N0 = 300; k0 = np.arange(N0)
Y0 = (1+k0)/3.0**k0; Y1 = (1+2*k0)/3.0**k0; Y2 = (1+4*k0/3.0)/3.0**k0
Yf = [Y0, Y1, Y2]
Ds = [(2*Y0[0]+Y0[1]), (Y1[0]+Y1[1]), (Y2[0]+Y2[1])]   # 8/3, 2, 16/9
def pmap(da):
    d = da.copy()
    for i, tk in enumerate([2,1,1]):
        a, b, D = Yf[i], Yf[(i+1) % 3], Ds[i]
        s0, s1 = (2.0, 1.0) if tk == 2 else (1.0, 1.0)
        dD = s0*d[0]+s1*d[1]
        dd = S2(d) if tk == 2 else S1(d)
        d = (dd - b*dD)/D
    return d
def pure(da):
    d = da.copy()
    for i, tk in enumerate([2,1,1]):
        dd = S2(d) if tk == 2 else S1(d)
        d = dd/Ds[i]
    return d
Mf = np.zeros((N0,N0)); Wf = np.zeros((N0,N0))
for j in range(N0):
    e = np.zeros(N0); e[j] = 1.0
    Mf[:,j] = pmap(e); Wf[:,j] = pure(e)
Rf = Mf - Wf; y0v = Y0
V = (Rf.T @ y0v)/(y0v @ y0v)
print('V[:5] =', np.array2string(V[:5], precision=8))

# ---- series identity check: (M^p e1)_1 == (W^p)_{1,1} + (2/3) sum V_j (W^{p-1})_{j,1}
e1 = np.zeros(N0); e1[1] = 1.0
d = e1.copy(); w = e1.copy()
maxdiff = 0.0
for p in range(1, 31):
    d = pmap(d); wprev = w; w = pure(w)
    lhs = d[1]
    rhs = w[1] + (2/3)*sum(V[j]*wprev[j] for j in range(6))
    maxdiff = max(maxdiff, abs(lhs-rhs))
print('series identity max diff p=1..30:', maxdiff)

# ---- amplitude via GF s-expansion ----
N = 800
Wm = np.zeros((N,N))
for j in range(N):
    e = np.zeros(N); e[j] = 1.0; Wm[:,j] = Wop(e)
def Gcol1(z):
    A = np.eye(N) - z*Wm
    e = np.zeros(N); e[1] = 1.0
    return np.linalg.solve(A, e)
ss = np.linspace(0.008, 0.08, 40)
Bv = []
for s in ss:
    z = 1 - s*s
    g = Gcol1(z)
    Bv.append(g[1] + (2*z/3)*sum(V[j]*g[j] for j in range(6)))
Bv = np.array(Bv)
X = np.vander(ss, 13, increasing=True)
cf, _, _, _ = np.linalg.lstsq(X, Bv, rcond=None)
print('s^1 coef (should be 0):', cf[1])
print('s^3 coef:', cf[3], ' -> amplitude ~', cf[3]*3/(4*np.sqrt(np.pi)))
