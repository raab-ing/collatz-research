# Iterate semi-infinite integer operator What on e_1; record
# a_p^{(j)} = (What^p)_{j,1} for j=0..JMAX.
# What (bulk, i>=1): (Wv)[i] = sum_{d=-2}^{4} C(6,d+2) v[i+d],  v[neg]=0
# What row 0:        (Wv)[0] = 14 v[0] + 20 v[1] + 15 v[2] + 6 v[3] + v[4]
#   (= bulk formula minus v[0], since bulk gives 15 v[0]+...) -> out[0]-=v[0]
import numpy as np
import sys, time

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
JMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
OUT = sys.argv[3] if len(sys.argv) > 3 else 'p4_what_seq.npy'

N = 4 * PMAX + 16
C = [1, 6, 15, 20, 15, 6, 1]  # coefficient for offset d = index-2, d=-2..4

def step(v):
    n = len(v)
    out = np.zeros(n)
    for d in range(-2, 5):
        c = C[d + 2]
        # out[i] += c*v[i+d], valid i>=1 (bulk), 0<=i+d<n
        i0 = max(1, -d)
        i1 = min(n - 1, n - 1 - d)
        if i0 > i1:
            continue
        out[i0:i1 + 1] += c * v[i0 + d:i1 + d + 1]
    # row 0 special: 14 v0 + 20 v1 + 15 v2 + 6 v3 + v4  (loop left it 0)
    out[0] = 14 * v[0] + 20 * v[1] + 15 * v[2] + 6 * v[3] + v[4]
    return out

v = np.zeros(N)
v[1] = 1.0
seq = np.zeros((PMAX + 1, JMAX + 1))
t0 = time.time()
for p in range(PMAX + 1):
    if p > 0:
        v = step(v)
    seq[p, :JMAX + 1] = v[:JMAX + 1]
    if p % 5000 == 0:
        print(f'p={p} t={time.time()-t0:.0f}s v1={v[1]:.3e}', flush=True)
np.save(OUT, seq)
print('saved', OUT, seq.shape)
