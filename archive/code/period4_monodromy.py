# Monodromy/defect-decay measurement for period-4 [T2,T2,T1,T1] exact orbit.
# Orbit profiles: y_i[k] = (A_i + B_i k)(1/2)^k + C_i rho^k (coefficients in Q(rho)).
# Steps: Y0 -T2/D1-> Y1 -T2/D2-> Y2 -T1/D3-> Y3 -T1/D4-> Y0.
# Linearized step: z = S(a)/D(a)  =>  dz[k] = (S(da)[k] - z[k]*dD)/D
#   dD = s0*da[0] + s1*da[1],  (s0,s1) = (2,1) for T2, (1,1) for T1.
import numpy as np
import mpmath as mp

mp.mp.dps = 50
rho = [x for x in mp.polyroots([4, 12, 39, 4])
       if abs(mp.im(x)) < mp.mpf('1e-30') and mp.re(x) < 0][0]
rho = float(mp.re(rho))
rstar = 0.5
N = 600
k = np.arange(N)

COEF = [
    [(1, 2/9, 1/18), (8/9, 7/36, 1/18), (0, -2/9, -1/18)],
    [(29/27, 4/27, 2/27), (49/36, 2/9, 1/9), (-2/27, -4/27, -2/27)],
    [(23/27, -2/27, 2/27), (17/9, 1/9, 2/9), (4/27, 2/27, -2/27)],
    [(1, 1/2, 0), (5/4, 1/2, 0), (0, -1/2, 0)],
]
def qc(a, b, c):
    return a + b * rho + c * rho * rho
Y = []
for ph in COEF:
    A, B, C = [qc(*t) for t in ph]
    Y.append((A + B * k) * rstar**k + C * rho**k)

def stencil(a, kind):
    if kind == 2:
        out = np.empty(N)
        out[0] = 2 * a[0] + a[1]
        out[1:-1] = 2 * a[1:-1] + a[2:] + a[:-2]
        out[-1] = 2 * a[-1] + a[-2]
        return out
    out = np.empty(N)
    out[:-1] = a[:-1] + a[1:]
    out[-1] = a[-1]
    return out

def Dval(a, kind):
    return (2 * a[0] + a[1]) if kind == 2 else (a[0] + a[1])

def step(a, kind):
    return stencil(a, kind) / Dval(a, kind)

STEPS = [2, 2, 1, 1]
pairs = [(Y[i], Y[(i + 1) % 4], STEPS[i]) for i in range(4)]

def lstep(a, da, b, kind):
    D = Dval(a, kind)
    s0, s1 = (2.0, 1.0) if kind == 2 else (1.0, 1.0)
    dD = s0 * da[0] + s1 * da[1]
    return (stencil(da, kind) - b * dD) / D

# nonlinear closure check
yy = Y[0].copy()
for i, tk in enumerate(STEPS):
    yy = step(yy, tk)
    print(f'nonlinear step{i}: closure err = {np.max(np.abs(yy - Y[(i+1)%4])):.3e}')

# defect seeded at depth 1, iterate linearized period map
d = np.zeros(N); d[1] = 1.0
MAXP = 24000
snaps = {}
watch = set([1,2,5,10,20,50,100,200,400,800,1200,1600,2000,3000,4000,6000,
             8000,10000,12000,16000,20000,24000])
p = 0
while p < MAXP:
    for (a, b, tk) in pairs:
        d = lstep(a, d, b, tk)
    p += 1
    if p in watch:
        snaps[p] = d[1]
ps = sorted(snaps)
amps = [abs(snaps[q]) for q in ps]
print('\nperiod  |d[1]|            local exponent   p^2.5*|d1|')
for i in range(1, len(ps)):
    if amps[i-1] > 0 and amps[i] > 0:
        le = np.log(amps[i-1] / amps[i]) / np.log(ps[i] / ps[i-1])
        sc = amps[i] * ps[i]**2.5
        print(f'{ps[i]:6d}  {amps[i]:.6e}   {le:+9.4f}   {sc:.6e}')
