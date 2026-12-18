"""Modular defect iteration for [T2,T2,T1,T1]: b_p mod q directly.

Same linear algebra as period4_bp_exact.py but all-F_q:
  Y_i[k] = (A_i + B_i k) 2^-k + C_i rho^k   (mod q)
  STEPS=[2,2,1,1];  d[1]=1 seed;  b_p = d[1] after each period.

rho -> root of 4x^3+12x^2+39x+4 mod q.
Output: bp4_modq_{q}_{idx}.txt lines 'p value'.
Valid for p < N/4 (defect reach).
"""
import sys, time
from fractions import Fraction as Fr

COEF_S = [
    [('1','2/9','1/18'), ('8/9','7/36','1/18'), ('0','-2/9','-1/18')],
    [('29/27','4/27','2/27'), ('49/36','2/9','1/9'), ('-2/27','-4/27','-2/27')],
    [('23/27','-2/27','2/27'), ('17/9','1/9','2/9'), ('4/27','2/27','-2/27')],
    [('1','1/2','0'), ('5/4','1/2','0'), ('0','-1/2','0')],
]
STEPS = [2, 2, 1, 1]

def parse_coef():
    out = []
    for ph in COEF_S:
        prof = []
        for t in ph:
            v = []
            for x in t:
                if '/' in x:
                    n, d = x.split('/'); v.append(Fr(int(n), int(d)))
                else:
                    v.append(Fr(int(x), 1))
            prof.append(tuple(v))
        out.append(prof)
    return out   # COEF[i] = [A,B,C] each a Q(rho) triple

def fq_eval(trip, rhoq, q):
    c0, c1, c2 = trip
    return ((c0.numerator % q) * pow(c0.denominator % q, q - 2, q)
            + ((c1.numerator % q) * pow(c1.denominator % q, q - 2, q)) % q * rhoq
            + ((c2.numerator % q) * pow(c2.denominator % q, q - 2, q)) % q * rhoq * rhoq) % q

def build_Y(q, rhoq, N):
    COEF = parse_coef()
    # A,B,C per profile -> F_q scalars
    Y = []
    inv2 = pow(2, q - 2, q)
    rho2 = rhoq * rhoq % q
    for ph in COEF:
        A, B, C = [fq_eval(t, rhoq, q) for t in ph]
        prof = [0] * N
        rk = 1
        p2 = 1
        for k in range(N):
            prof[k] = ((A + B * k) * p2 + C * rk) % q
            rk = rk * rhoq % q
            p2 = p2 * inv2 % q
        Y.append(prof)
    return Y

def run(q, rhoq, N, PMAX, tag):
    Y = build_Y(q, rhoq, N)
    # Dinv_i
    Dinv = []
    for i, tk in enumerate(STEPS):
        a = Y[i]
        if tk == 2:
            D = (2 * a[0] + a[1]) % q
        else:
            D = (a[0] + a[1]) % q
        Dinv.append(pow(D, q - 2, q))
    d = [0] * N
    d[1] = 1
    out = []
    t0 = time.time()
    for p in range(0, PMAX + 1):
        if p > 0:
            for i in range(4):
                a, b, tk = Y[i], Y[(i + 1) % 4], STEPS[i]
                Di = Dinv[i]
                s0, s1 = (2, 1) if tk == 2 else (1, 1)
                dD = (s0 * d[0] + s1 * d[1]) % q
                # stencil(d, tk)
                if tk == 2:
                    st = [0] * N
                    st[0] = (2 * d[0] + d[1]) % q
                    for k in range(1, N - 1):
                        st[k] = (2 * d[k] + d[k + 1] + d[k - 1]) % q
                    st[N - 1] = (2 * d[N - 1] + d[N - 2]) % q
                else:
                    st = [0] * N
                    for k in range(N - 1):
                        st[k] = (d[k] + d[k + 1]) % q
                    st[N - 1] = d[N - 1]
                # out[k] = (st[k] - b[k]*dD) * Di
                d = [((st[k] - b[k] * dD) * Di) % q for k in range(N)]
        out.append(d[1])
        if p % 200 == 0 and p > 0:
            print(f'  {tag} p={p} t={time.time()-t0:.0f}s', flush=True)
    fn = f'bp4_modq_{tag}.txt'
    with open(fn, 'w') as f:
        for p, v in enumerate(out):
            f.write(f'{p} {v}\n')
    print(f'{tag}: done {PMAX} terms N={N} in {time.time()-t0:.0f}s -> {fn}', flush=True)

def f_eval_mod(x, q):
    return (4 + 39 * x + 12 * x * x + 4 * x * x * x) % q

if __name__ == '__main__':
    # args: q rhoq N PMAX tag
    q = int(sys.argv[1]); rhoq = int(sys.argv[2])
    N = int(sys.argv[3]); PMAX = int(sys.argv[4]); tag = sys.argv[5]
    run(q, rhoq, N, PMAX, tag)
