"""Part 2: pinned cone count (31) at upper records + Stirling C1 coefficient (33)."""
import math
from math import comb, floor, ceil, log, sqrt, pi, exp

gamma = math.log(2)/math.log(3)
def frac(x): return x - floor(x)

# upper records
ups=[]; maxf=-1.0
for k in range(1, 1200):
    f = frac(k*gamma)
    if f > maxf: maxf=f; ups.append(k)
print('upper records <1200:', ups)

def count_pinned_cone(k):
    # cone words length k: W_j >= ceil(j gamma) for ALL j=1..k, with W_k = ceil(k gamma) exactly (minimal)
    target = ceil(k*gamma - 1e-12)
    dp = {0:1}
    for j in range(1, k+1):
        mw = ceil(j*gamma - 1e-12)
        nd = {}
        for w,c in dp.items():
            for nw in (w, w+1):
                if nw >= mw:
                    nd[nw] = nd.get(nw,0)+c
        dp = nd
    return dp.get(target, 0), target

print('\n--- count (31): pinned cone words vs (1/k)C(k,ceil) ---')
for k in sorted(set(ups[:8]) | {5,8,27,46}):
    if k < 2: continue
    cnt, q = count_pinned_cone(k)
    cat = comb(k,q)/k
    exact = comb(k,q)%k==0
    tag = 'UPPER-REC' if k in ups else 'not-upper'
    print(f'  k={k:4d} q={q:4d} count={cnt:>15} (1/k)C={cat:>20.1f} match={cnt==cat and exact} [{tag}]')

# --- Stirling expansion coefficient C1 (33) ---
print('\n--- Stirling C1 verification: (1/k)C(k,kp+s) expansion ---')
p = gamma; v = p*(1-p)
def H(pp): return -pp*log(pp)-(1-pp)*log(1-pp)
def exact_count(k,s):
    q = round(k*p)+s  # careful: q = kp+s must be integer; use q integer closest
    return None
# use exact integer k, q; define s = q - k*p real displacement
def expansion_ratio(k, q):
    s = q - k*p
    exact = comb(k,q)/k
    lead = exp(k*H(p))/sqrt(2*pi*v)/k**1.5 * ((1-p)/p)**s
    return exact/lead, s
print('  k     q    s        exact/lead   predicted 1+C1/k')
for k in [100, 200, 400, 800]:
    q = round(k*p)
    r, s = expansion_ratio(k,q)
    C1 = -(s*s+(1-2*p)*s)/(2*v) + (1-1/v)/12
    pred = 1 + C1/k
    print(f'  {k:5d} {q:4d} {s:+.4f}  {r:.8f}     {pred:.8f}   diff={(r-pred):.2e} (should be O(1/k^2)~{1/k**2:.1e})')
