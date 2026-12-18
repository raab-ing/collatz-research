# High-precision period-4 resolvent (real embedding at rho_real, mpmath dps=80).
# Goal: extract V_j, Y0[1], D_i to ~1e-40 so they can be identified in Q(rho).
import mpmath as mp

mp.mp.dps = 80
roots = mp.polyroots([4, 12, 39, 4])
rho = [x for x in roots if abs(mp.im(x)) < mp.mpf('1e-40') and mp.re(x) < 0][0]
rho = mp.re(rho)
rstar = mp.mpf('0.5')
N0 = 120
k = list(range(N0))

COEF = [
    [(1, mp.mpf(2)/9, mp.mpf(1)/18), (mp.mpf(8)/9, mp.mpf(7)/36, mp.mpf(1)/18), (0, -mp.mpf(2)/9, -mp.mpf(1)/18)],
    [(mp.mpf(29)/27, mp.mpf(4)/27, mp.mpf(2)/27), (mp.mpf(49)/36, mp.mpf(2)/9, mp.mpf(1)/9), (-mp.mpf(2)/27, -mp.mpf(4)/27, -mp.mpf(2)/27)],
    [(mp.mpf(23)/27, -mp.mpf(2)/27, mp.mpf(2)/27), (mp.mpf(17)/9, mp.mpf(1)/9, mp.mpf(2)/9), (mp.mpf(4)/27, mp.mpf(2)/27, -mp.mpf(2)/27)],
    [(1, mp.mpf('0.5'), 0), (mp.mpf('1.25'), mp.mpf('0.5'), 0), (0, -mp.mpf('0.5'), 0)],
]
def qc(a, b, c):
    return a + b * rho + c * rho * rho
Y = []
for ph in COEF:
    A, B, C = [qc(*t) for t in ph]
    Y.append([(A + B * kk) * rstar**kk + C * rho**kk for kk in k])

def stencil(a, kind):
    # a: list of mpf length N0 -> list of mpf
    if kind == 2:
        out = [mp.mpf(0)] * N0
        out[0] = 2 * a[0] + a[1]
        for i in range(1, N0 - 1):
            out[i] = 2 * a[i] + a[i + 1] + a[i - 1]
        out[N0 - 1] = 2 * a[N0 - 1] + a[N0 - 2]
        return out
    out = [mp.mpf(0)] * N0
    for i in range(N0 - 1):
        out[i] = a[i] + a[i + 1]
    out[N0 - 1] = a[N0 - 1]
    return out

def Dval(a, kind):
    return (2 * a[0] + a[1]) if kind == 2 else (a[0] + a[1])

STEPS = [2, 2, 1, 1]
pairs = [(Y[i], Y[(i + 1) % 4], STEPS[i]) for i in range(4)]
Ds = [Dval(a, tk) for (a, b, tk) in pairs]
print('D_i =', [mp.nstr(d, 30) for d in Ds])
print('Dprod =', mp.nstr(mp.fprod(Ds), 30))

def pmap(da):
    d = da[:]
    for (a, b, tk) in pairs:
        D = Dval(a, tk)
        s0, s1 = (mp.mpf(2), mp.mpf(1)) if tk == 2 else (mp.mpf(1), mp.mpf(1))
        dD = s0 * d[0] + s1 * d[1]
        st = stencil(d, tk)
        d = [(st[i] - b[i] * dD) / D for i in range(N0)]
    return d

def pure(da):
    d = da[:]
    for (a, b, tk) in pairs:
        D = Dval(a, tk)
        st = stencil(d, tk)
        d = [st[i] / D for i in range(N0)]
    return d

# Build Rf = M - W column by column (N0 x N0, but we only need its action on y0 and e1)
# Rf^T y0 = sum over columns j of Rf[:,j]*y0[j];  (Rf e_j) = pmap(e_j)-pure(e_j)
# We need V = (y0 @ Rf)/(y0@y0) i.e. V_j relates to column j. Actually
# Rf = y0 V^T  =>  Rf[i,j] = y0[i]*V[j].  So V[j] = Rf[i0,j]/y0[i0] for any i0 with y0[i0]!=0.
# Take i0=1 (y0[1]!=0).  Compute Rf[:,j] for each j -> column, read entry [1].
y0 = Y[0]
y0norm = mp.fsum(y0[i] * y0[i] for i in range(N0))
V = [mp.mpf(0)] * N0
for j in range(N0):
    e = [mp.mpf(0)] * N0
    e[j] = mp.mpf(1)
    rm = pmap(e)
    rp = pure(e)
    col1 = rm[1] - rp[1]          # Rf[1,j]
    V[j] = col1 / y0[1]           # since Rf[1,j]=y0[1]*V[j]
# verify rank-1 on a few random entries
import random
random.seed(1)
maxres = mp.mpf(0)
for _ in range(30):
    i = random.randrange(N0); j = random.randrange(N0)
    e = [mp.mpf(0)] * N0; e[j] = mp.mpf(1)
    rm = pmap(e); rp = pure(e)
    rij = rm[i] - rp[i]
    pred = y0[i] * V[j]
    maxres = max(maxres, abs(rij - pred))
print('rank1 residual (30 samples):', mp.nstr(maxres, 5))
print('Y0[1] =', mp.nstr(y0[1], 40))
print('V[0:6] =', [mp.nstr(v, 20) for v in V[:6]])
for j in range(6):
    print(f'V[{j}] =', mp.nstr(V[j], 40))

# PSLQ each V_j and Y0[1] against {1, rho, rho^2}
def ps_qrho(x, tag):
    try:
        rel = mp.pslq([mp.mpf(1), rho, rho * rho, x], tol=mp.mpf('1e-60'), maxcoeff=10**8)
        if rel:
            print(f'{tag}: PSLQ Q(rho) relation {rel}')
        else:
            print(f'{tag}: not in Q(rho) (pslq none)')
    except Exception as ex:
        print(f'{tag}: pslq err {ex}')

ps_qrho(y0[1], 'Y0[1]')
for j in range(6):
    ps_qrho(V[j], f'V[{j}]')
ps_qrho(Ds[0], 'D0')

# save high-precision values
with open('p4_hp_values.txt', 'w') as f:
    f.write('rho = %s\n' % mp.nstr(rho, 60))
    f.write('Y0_1 = %s\n' % mp.nstr(y0[1], 60))
    for j in range(N0):
        if V[j] != 0:
            f.write('V[%d] = %s\n' % (j, mp.nstr(V[j], 60)))
    for i, d in enumerate(Ds):
        f.write('D[%d] = %s\n' % (i, mp.nstr(d, 60)))
print('saved p4_hp_values.txt')
