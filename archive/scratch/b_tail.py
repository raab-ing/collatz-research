"""Dump c[t] profile and one-sided edge tails for the pinned bridge."""
import numpy as np, math, sys, json
sys.path.insert(0, 'scratch')
from b_profile import contrib_profile

cases = [(988,624),(1976,1247),(3000,1893),(3952,2494),(5000,3155)]
out = {}
for n, wn in cases:
    c = contrib_profile(n, wn)
    np.save(f'scratch/cprof_{n}.npy', c)
    # left tail: sum_{t=T}^{n//2} c[t]; right tail symmetric
    row = {'n': n, 'meanB': float(c.sum())}
    for T in [10,25,50,100,200,400,800,1600]:
        if T < n//2:
            row[f'ltail{T}'] = float(c[T:n//2].sum())
            row[f'cumL{T}'] = float(c[:T].sum())
    # sample c[t] at fixed absolute times (meander-marginal convergence check)
    for t in [10,25,50,100,200,400,800]:
        if t < n:
            row[f'c{t}'] = float(c[t])
    out[str(n)] = row
    print(json.dumps(row), flush=True)
json.dump(out, open('scratch/cprof_summary.json','w'), indent=1)
