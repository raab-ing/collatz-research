# High-precision banded iteration of W=What/Dprod using gmpy2.mpfr.
# Records c_p^{(j)}=(W^p)_{j,1}, j=0..JMAX, to PMAX.
import sys, time
import gmpy2
from gmpy2 import mpfr

gmpy2.get_context().precision = int(sys.argv[4]) if len(sys.argv) > 4 else 200  # bits ~60 digits
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
JMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
OUT = sys.argv[3] if len(sys.argv) > 3 else 'p4_cseq_mpfr.txt'
NROW = int(float(sys.argv[5]) * PMAX) + 16 if len(sys.argv) > 5 else int(1.5 * PMAX) + 16

C = [mpfr(x) / mpfr(729) * mpfr(16) for x in (1, 6, 15, 20, 15, 6, 1)]  # C(6,d+2)/Dprod
R0 = [mpfr(x) / mpfr(729) * mpfr(16) for x in (14, 20, 15, 6, 1)]

N = NROW
v = [mpfr(0)] * N
v[1] = mpfr(1)

# precompute (d, c, i0, i1) once
ops = []
for d in range(-2, 5):
    i0 = max(1, -d)
    i1 = min(N - 1, N - 1 - d)
    if i0 <= i1:
        ops.append((d, C[d + 2], i0, i1))

out = open(OUT, 'w')
t0 = time.time()
for p in range(PMAX + 1):
    if p > 0:
        nv = [mpfr(0)] * N
        for (d, c, i0, i1) in ops:
            if d >= 0:
                for i in range(i0, i1 + 1):
                    nv[i] += c * v[i + d]
            else:
                for i in range(i0, i1 + 1):
                    nv[i] += c * v[i + d]
        nv[0] = R0[0] * v[0] + R0[1] * v[1] + R0[2] * v[2] + R0[3] * v[3] + R0[4] * v[4]
        v = nv
    out.write(' '.join(str(v[j]) for j in range(JMAX + 1)) + '\n')
    if p % 500 == 0:
        print(f'p={p} t={time.time()-t0:.0f}s c1={v[1]}', flush=True)
out.close()
print('saved', OUT, 'PMAX', PMAX, 'N', N, 'time %.0f' % (time.time() - t0))
