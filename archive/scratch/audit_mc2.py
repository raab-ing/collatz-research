import numpy as np, math, time
from numba import njit

@njit(cache=True)
def mc(n, p, seed):
    np.random.seed(seed)
    H = np.empty(n)
    for i in range(n):
        S = 0.0
        while True:
            if np.random.random() < p:
                S += 1.0 - p
            else:
                S -= p
            if S > 0.0:
                H[i] = S
                break
    return H

p = 1.0 / math.log2(3.0)
a = 1.0 - p
for n in [300000, 300000]:
    t0 = time.time()
    H = mc(n, p, int(time.time()) % 2**31)
    m1 = H.mean(); m2 = np.mean(H*H)
    atom = np.mean(np.abs(H - a) < 1e-12)
    print('n=%d mean=%.6f E2=%.6f delta=%.6f atom=%.4f (%.0fs)' %
          (n, m1, m2, m2/(2*m1), atom, time.time()-t0), flush=True)
    np.save('audit_mc_H.npy', H)
