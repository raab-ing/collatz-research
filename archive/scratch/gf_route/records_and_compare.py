"""Records of alpha=log2(3): (k,d) with k=ceil(d*alpha), d/k -> rho from below.
Generate upper records, then compare irrational ballotPosWeight vs rational-boundary DP.
"""
import math

alpha = math.log2(3.0)
rho = 1.0/alpha

# upper records: k = ceil(d*alpha); record if k - d*alpha is a new minimum
# equivalently d/k best approx to rho from below.
recs = []
best = float('inf')
d = 1
while d <= 200000:
    k = math.ceil(d*alpha - 1e-12)   # careful: d*alpha irrational
    # recompute exactly-ish
    k = int(math.floor(d*alpha)) + 1
    gap = k - d*alpha                # in (0,1); smaller gap = better approx
    if gap < best - 1e-15:
        best = gap
        recs.append((k, d, gap))
    d += 1

print('num records d<=200000:', len(recs))
for k, d, gap in recs[:20]:
    print(f'  k={k} d={d} d/k={d/k:.10f} gap={gap:.3e} rho-d/k={(rho-d/k):.3e}')
print('...')
for k, d, gap in recs[-10:]:
    print(f'  k={k} d={d} d/k={d/k:.10f} gap={gap:.3e}')

import json
json.dump([[k,d] for k,d,g in recs], open('scratch/gf_route/records.json','w'))
print('saved', len(recs), 'records')
