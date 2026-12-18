"""Test whether pinned rational-slope meander counts have exact ballot-type closed forms.
Classical: paths (0,0)->(n,h) staying positive: count = (h/n)*binom(n,(n+h)/2) variants.
Here: steps {0,+1}, boundary w_t*k > t*d strict, count pinned at (L, w0).
Candidate generalizations to test numerically.
"""
from math import comb, gcd

def dp_count(k, d, L, w0):
    """count paths length L ending height w0, staying w_t*k > t*d for all 1<=t<=L"""
    dp = {0:1}
    for t in range(1, L+1):
        mw = (t*d)//k + 1  # smallest w with wk > td
        nd = {}
        for w,c in dp.items():
            for nw in (w, w+1):
                if nw >= mw:
                    nd[nw] = nd.get(nw,0)+c
        dp = nd
    return dp.get(w0, 0)

# test at record (k,d) = (27,17): various L, w0
print('--- raw counts vs binomial ratios ---')
k,d = 27,17
for L in [20, 23, 25, 26]:
    for w0 in [d-2, d-3, d-1]:
        if w0 > L: continue
        cnt = dp_count(k,d,L,w0)
        total = comb(L, w0) if 0<=w0<=L else 0
        # classical ballot-style: fraction of all paths = ?
        # chord at (k,d); endpoint displacement below chord: chord height at L is Ld/k; w0 - Ld/k
        clearance_num = w0*k - L*d   # negative means below chord
        print(f'  L={L} w0={w0}: count={cnt}, C(L,w0)={total}, ratio={cnt/total if total else 0:.6f}, w0k-Ld={clearance_num}')
print()
print('--- test candidate: count = ((d - w0_at_end_deficit)/k) * C(L,w0)? look at ratio structure ---')
# Cycle lemma heuristic: fraction of paths surviving boundary often equals clearance/L-type factor.
# try: ratio vs (k*w0 - L*d + k)/ (L*k)  hmm -- just print ratio*L and ratio/(clearance) patterns
k,d = 27,17
print('L  w0  count/C(L,w0)  times L    times L*k/(d)')
for L in [20, 23]:
    for w0 in [10, 12, 14]:
        cnt = dp_count(k,d,L,w0)
        total = comb(L, w0)
        if total:
            r = cnt/total
            print(f'{L} {w0}: {r:.6f}  {r*L:.4f}  deficit w0k-Ld = {w0*k-L*d}')
