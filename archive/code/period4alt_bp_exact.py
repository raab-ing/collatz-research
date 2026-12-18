# Exact rational b_p for [T2,T1,T2,T1] (period-4 alternating, rational orbit).
# Orbit: phase A (before T2): y[k]=(1+k)2^-k, D=3
#        phase B (before T1): y[k]=(1+3k/2)2^-k, D=9/4
# Y0=Y2=A, Y1=Y3=B.  Steps [T2,T1,T2,T1].
# Defect: d[1]=1 seed; b_p = d[1] after p periods (4 lsteps each).
from fractions import Fraction as Fr
import sys, time

N = int(sys.argv[2]) if len(sys.argv) > 2 else 200
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400
OUT = sys.argv[3] if len(sys.argv) > 3 else 'bp4alt_exact.txt'

rstar = Fr(1, 2)
def prof(A, B):
    return [(A + B * k) * rstar**k for k in range(N)]

YA = prof(Fr(1), Fr(1))          # (1+k)/2^k
YB = prof(Fr(1), Fr(3, 2))       # (1+3k/2)/2^k
Y = [YA, YB, YA, YB]
STEPS = [2, 1, 2, 1]
Ds = [Fr(3), Fr(9, 4), Fr(3), Fr(9, 4)]
Dinv = [1 / d for d in Ds]

def stencil(d, kind):
    n = len(d)
    out = [Fr(0)] * n
    if kind == 2:
        out[0] = 2 * d[0] + d[1]
        for k in range(1, n - 1):
            out[k] = 2 * d[k] + d[k + 1] + d[k - 1]
        out[n - 1] = 2 * d[n - 1] + d[n - 2]
    else:
        for k in range(n - 1):
            out[k] = d[k] + d[k + 1]
        out[n - 1] = d[n - 1]
    return out

def lstep(d, i):
    a, b, tk = Y[i], Y[(i + 1) % 4], STEPS[i]
    Di = Dinv[i]
    s0, s1 = (Fr(2), Fr(1)) if tk == 2 else (Fr(1), Fr(1))
    dD = s0 * d[0] + s1 * d[1]
    st = stencil(d, tk)
    return [(st[k] - b[k] * dD) * Di for k in range(N)]

if __name__ == '__main__':
    d = [Fr(0)] * N
    d[1] = Fr(1)
    t0 = time.time()
    with open(OUT, 'w') as f:
        for p in range(1, PMAX + 1):
            for i in range(4):
                d = lstep(d, i)
            f.write(f'{p} {d[1].numerator}/{d[1].denominator}\n')
            if p % 50 == 0:
                print(f'p={p} t={time.time()-t0:.0f}s', flush=True)
    print('done', PMAX, 'terms in', time.time() - t0, 's')
