"""Bubble-vs-floor audit for first-crossing words (Direction 2).

For each first-crossing word W of length k (count path >= staircase on proper
prefixes, crosses at k, weight d=floor(k*gamma)):
  - bubble height H = max_t (W_t - w_t^b),  w_t^b = floor(t*gamma)
  - q_W = sum_{i=1}^d 3^{d-i} 2^{alpha_i},  alpha_i = pos of i-th 1 (0-indexed)
  - D_W = 2^k - 3^d
  - r_W = least positive residue of -q_W * 3^{-d} mod 2^k   (= least realizer)
  - threshold = q_W / D_W ;  margin = r_W - threshold  (descent iff > 0)

Look for correlation between H and margin / violations.
"""
import sys
from math import floor, log, ceil

GAMMA = log(2) / log(3)
LOG32 = log(2) * 3  # not needed

def reqs_upto(K):
    """req[t] = min w: 3^w >= 2^t  via integer compare."""
    req = [0] * (K + 1)
    p3 = [1]
    for i in range(1, K + 2):
        p3.append(p3[-1] * 3)
    p2 = [1] * (K + 1)
    for i in range(1, K + 1):
        p2[i] = p2[i - 1] * 2
    for t in range(K + 1):
        w = 0
        while p3[w] < p2[t]:
            w += 1
        req[t] = w
    return req

def wb_path(k):
    """w_t^b = floor(t*gamma) for t=0..k (prefix counts of mechanical word)."""
    return [int(floor(t * GAMMA + 1e-12)) for t in range(k + 1)]

def enumerate_fc(k, req):
    """yield first-crossing words of length k as lists of bits (index 0..k-1).
    Constraint: W_t >= req[t] for t=1..k-1 ; W_k <= req[k]-1 ; last bit free but
    weight d = W_k must equal floor(k*gamma) (unique when exists)."""
    d_target = int(floor(k * GAMMA + 1e-12))
    words = []
    path = [0] * k

    def dfs(pos, w):
        # pos = next index; w = ones in path[0:pos]
        if pos == k:
            if w == d_target:
                words.append(tuple(path))
            return
        L = pos + 1  # prefix length after placing this bit
        for b in (0, 1):
            w2 = w + b
            if L <= k - 1:
                if w2 < req[L]:
                    continue
            else:
                if w2 != d_target:
                    continue
            # prune: can we still reach d_target? remaining positions pos+1..k-1 count = k-1-pos
            rem = k - 1 - pos
            if w2 > d_target or w2 + rem < d_target:
                continue
            path[pos] = b
            dfs(pos + 1, w2)
        path[pos] = 0

    dfs(0, 0)
    return words

def analyze(word, k, req, wb):
    ones = [i for i, b in enumerate(word) if b == 1]
    d = len(ones)
    # bubble height
    w = 0
    H = 0
    argmax = 0
    for t in range(1, k + 1):
        w += word[t - 1]
        e = w - wb[t]
        if e > H:
            H = e
            argmax = t
    # q_W
    q = 0
    for idx, a in enumerate(ones):
        i = idx + 1
        q += (3 ** (d - i)) * (2 ** a)
    D = (2 ** k) - (3 ** d)
    # r_W = least positive residue of -q * 3^{-d} mod 2^k
    M = 1 << k
    qm = q % M
    inv = pow(pow(3, d, M), -1, M)
    r = (-qm * inv) % M
    if r == 0:
        r = M
    thr = q / D
    return dict(H=H, argmax=argmax, d=d, q=q, D=D, r=r, thr=thr,
                margin=r - thr, word=word)

def frac_k_gamma(k):
    x = k * GAMMA
    return x - floor(x)

def main():
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    K = kmax + 2
    req = reqs_upto(K)
    wb = wb_path(kmax + 1)
    # only k where {k*gamma} < gamma (first-crossing words exist)
    print(" k   {kg}    d   words     minH  maxH   minMargin        viol")
    for k in range(3, kmax + 1):
        fg = frac_k_gamma(k)
        if fg >= GAMMA:
            continue
        words = enumerate_fc(k, req)
        if not words:
            continue
        res = [analyze(w, k, req, wb) for w in words]
        margins = [r['margin'] for r in res]
        Hs = [r['H'] for r in res]
        viol = sum(1 for m in margins if m <= 0)
        # correlation: margin vs H
        # bucket by H
        print(f"{k:3d} {fg:.4f} {res[0]['d']:3d} {len(words):8d} "
              f"{min(Hs):4d} {max(Hs):4d} {min(margins):14.4g} {viol}")
        # detail for small k
        if k <= 22:
            for r in sorted(res, key=lambda x: -x['H'])[:3]:
                print(f"      H={r['H']}@{r['argmax']} r={r['r']} thr={r['thr']:.4g} "
                      f"marg={r['margin']:.4g} w={''.join(map(str,r['word']))}")

if __name__ == '__main__':
    main()
