# Fast high-precision GF Puiseux extraction using gmpy2.mpfr (C-speed).
# G_W(j,1;z)=sum c_p z^p, z=1-s^2.  c_p known to p=P0 (mpfr file);
# tail via e_k asymptotic fit.  Save G values for Puiseux fitting.
import sys, time
import gmpy2
from gmpy2 import mpfr

gmpy2.get_context().precision = int(sys.argv[6]) if len(sys.argv) > 6 else 200  # ~60 digits
fn = sys.argv[1] if len(sys.argv) > 1 else 'p4_cseq_mpfr.txt'
P1 = int(sys.argv[2]) if len(sys.argv) > 2 else 400000
NCOR = int(sys.argv[3]) if len(sys.argv) > 3 else 6
FITLO = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
FITHI = int(sys.argv[5]) if len(sys.argv) > 5 else 10000

# ---- load c_p as mpfr ----
rows = []
with open(fn) as f:
    for line in f:
        t = line.split()
        if t:
            rows.append([mpfr(x) for x in t])
P0 = len(rows) - 1
JMAX = len(rows[0]) - 1
print('loaded p=%d JMAX=%d prec=%d' % (P0, JMAX, gmpy2.get_context().precision), flush=True)

# ---- fit e_k : c_p p^{3/2} = sum_k e_k p^{-k} on [FITLO,FITHI] ----
NC = NCOR
A = [[mpfr(0)] * NC for _ in range(NC)]
for p in range(FITLO, FITHI + 1):
    pinv = [mpfr(1) / mpfr(p) ** k for k in range(2 * NC)]
    for k in range(NC):
        for l in range(NC):
            A[k][l] += pinv[k + l]

def solve6(M, b):
    # Gaussian elimination for small system
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(M)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        for r in range(col + 1, n):
            f = M[r][col] / M[col][col]
            for cc in range(col, n + 1):
                M[r][cc] -= f * M[col][cc]
    x = [mpfr(0)] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][cc] * x[cc] for cc in range(r + 1, n))) / M[r][r]
    return x

E = {}
for j in range(JMAX + 1):
    b = [mpfr(0)] * NC
    for p in range(FITLO, FITHI + 1):
        y = rows[p][j] * mpfr(p) ** mpfr('1.5')
        for k in range(NC):
            b[k] += y / mpfr(p) ** k
    E[j] = solve6(A, b)
print('e0 per j:', [str(E[j][0])[:18] for j in range(JMAX + 1)], flush=True)

# ---- s grid ----
sgrid = [mpfr(x) for x in ['0.08','0.06','0.05','0.04','0.032','0.025','0.02','0.016','0.012','0.010','0.008','0.006']]
t0 = time.time()
out = open('p4_Gvals_mpfr.txt', 'w')
out.write('sgrid ' + ' '.join(str(s) for s in sgrid) + '\n')

for j in range(JMAX + 1):
    Ej = E[j]
    # build c list to P1 (known + tail)
    c = [rows[p][j] for p in range(P0 + 1)]
    for p in range(P0 + 1, P1 + 1):
        pinv = mpfr(1) / mpfr(p)
        ssum = mpfr(0)
        pk = mpfr(1)
        for k in range(NC):
            ssum += Ej[k] * pk
            pk *= pinv
        c.append(ssum * mpfr(p) ** mpfr('-1.5'))
    Gs = []
    for s in sgrid:
        z = 1 - s * s
        # truncate Horner at pmax ~ min(P1, 9/s^2)
        pmax = min(P1, int(9.0 / float(s * s)) + 2)
        acc = mpfr(0)
        # iterate from high p down; skip beyond pmax
        for idx in range(pmax, -1, -1):
            acc = acc * z + c[idx]
        Gs.append(acc)
    out.write(f'j={j} ' + ' '.join(str(g) for g in Gs) + '\n')
    out.flush()
    print(f'j={j} done t={time.time()-t0:.0f}s', flush=True)
    del c
out.close()
print('saved p4_Gvals_mpfr.txt')
