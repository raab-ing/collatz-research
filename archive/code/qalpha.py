# Q(alpha) arithmetic where alpha = y0 = B(1), root of
#   cub1: 4096 a^3 + 1049760 a^2 + 561201696 a - 387420489 = 0
# Element = triple (c0,c1,c2) of Fractions = c0 + c1 a + c2 a^2.
# Reduction: a^3 = (387420489 - 561201696 a - 1049760 a^2)/4096
from fractions import Fraction as Fr

A3C = [Fr(387420489, 4096), Fr(-561201696, 4096), Fr(-1049760, 4096)]  # a^3 = A3C0 + A3C1 a + A3C2 a^2
A3C0, A3C1, A3C2 = A3C

def qadd(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def qsub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def qneg(a): return (-a[0], -a[1], -a[2])
def qscale(a, v): return (a[0] * v, a[1] * v, a[2] * v)
def qzero(): return (Fr(0), Fr(0), Fr(0))
def qis0(a): return a[0] == 0 and a[1] == 0 and a[2] == 0

def qmul(a, b):
    # polynomial mult deg<=4 then reduce a^3,a^4
    d = [Fr(0)] * 5
    for i in range(3):
        for j in range(3):
            d[i + j] += a[i] * b[j]
    # a^3 -> A3C ; a^4 = a*a^3 -> a*A3C
    # contribution of d3*a^3 + d4*a^4
    # a^4 = a0*A3C + (a1*A3C + a0*A3C1... ) -- do directly: a^4 = a * a^3 = a*(A3C0+A3C1 a+A3C2 a^2)
    # = A3C0 a + A3C1 a^2 + A3C2 a^3 = A3C0 a + A3C1 a^2 + A3C2*(A3C0+A3C1 a+A3C2 a^2)
    a4 = [A3C2 * A3C0, A3C0 + A3C2 * A3C1, A3C1 + A3C2 * A3C2]
    out = [Fr(0)] * 3
    for i in range(3):
        out[i] += d[i]
    # d3 * a^3
    for i in range(3):
        out[i] += d[3] * A3C[i]
    # d4 * a^4
    for i in range(3):
        out[i] += d[4] * a4[i]
    return tuple(out)

def qinv(a):
    # solve a*x = 1 in Q(a): linear system over Q (3x3)
    # multiplication-by-a matrix columns: a*1, a*a, a*a^2
    c0 = a
    c1 = qmul(a, (Fr(0), Fr(1), Fr(0)))   # a*rho-> a*alpha
    c2 = qmul(c1, (Fr(0), Fr(1), Fr(0)))
    M = [[c0[0], c1[0], c2[0]], [c0[1], c1[1], c2[1]], [c0[2], c1[2], c2[2]]]
    rhs = [Fr(1), Fr(0), Fr(0)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        rhs[col], rhs[piv] = rhs[piv], rhs[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        rhs[col] /= pv
        for r in range(3):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [v - f * w for v, w in zip(M[r], M[col])]
                rhs[r] -= f * rhs[col]
    return (rhs[0], rhs[1], rhs[2])

ALPHA = (Fr(0), Fr(1), Fr(0))  # y0 = alpha itself

def tofloat(a):
    import mpmath as mp
    rho = mp.findroot(lambda x: 4096 * x**3 + 1049760 * x**2 + 561201696 * x - 387420489, mp.mpf('0.7'))
    return float(a[0]) + float(rho) * float(a[1]) + float(rho) ** 2 * float(a[2])

if __name__ == '__main__':
    # self-test: alpha^3 should equal A3C
    a3 = qmul(qmul(ALPHA, ALPHA), ALPHA)
    print('alpha^3 =', a3)
    print('expect  =', A3C)
    print('match:', a3 == tuple(A3C))
    # inverse test
    inv = qinv(ALPHA)
    print('alpha*alpha^-1 =', qmul(ALPHA, inv))
    print('float(alpha) =', tofloat(ALPHA))
