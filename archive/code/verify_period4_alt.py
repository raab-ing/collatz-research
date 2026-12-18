# EXACT verification of [T2,T1,T2,T1] orbit — period-4 double cover of alternating
# Orbit collapses to period-2 symmetry: Y0=Y2, Y1=Y3, purely rational (C=0).
#   phase A (before T2): y[k] = (1+k)(1/2)^k        D = 3
#   phase B (before T1): y[k] = (1+3k/2)(1/2)^k     D = 9/4
# D-product = 3 * 9/4 * 3 * 9/4 = 729/16 = Lambda(2,2) exactly.
from fractions import Fraction as F

rstar = F(1, 2)
phases = [(F(1), F(1)), (F(1), F(3, 2)), (F(1), F(1)), (F(1), F(3, 2))]  # (A,B), C=0
Ds = [F(3), F(9, 4), F(3), F(9, 4)]

def yval(AB, k):
    A, B = AB
    return (A + B * k) * rstar**k

def T2row(y, k):
    if k == 0:
        return 2 * y(0) + y(1)
    return 2 * y(k) + y(k + 1) + y(k - 1)

def T1row(y, k):
    return y(k) + y(k + 1)

steps = [2, 1, 2, 1]
allok = True
for i, tk in enumerate(steps):
    yprev = lambda k, idx=i: yval(phases[idx], k)
    ynext = lambda k, idx=(i + 1) % 4: yval(phases[idx], k)
    maxres = F(0)
    for k in range(20):
        lhs = T2row(yprev, k) if tk == 2 else T1row(yprev, k)
        rhs = ynext(k) * Ds[i]
        d = abs(lhs - rhs)
        if d > maxres:
            maxres = d
    ok = (maxres == 0)
    print(f'step{i} T{tk}: max residual = {maxres}  {"EXACT ZERO" if ok else "NONZERO"}')
    allok = allok and ok

prod = Ds[0] * Ds[1] * Ds[2] * Ds[3]
print('D product:', prod, 'vs 729/16:', F(729, 16), 'match:', prod == F(729, 16))
print('OVERALL:', '[T2,T1,T2,T1] ORBIT EXACTLY VERIFIED' if allok and prod == F(729, 16) else 'FAILED')
