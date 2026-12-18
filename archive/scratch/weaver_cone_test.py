"""Weaver-cone test: least positive realizer of dominating (never-crossing) words.

Never-crossing  <=>  count path W_t >= ceil(t*gamma) for all t (gamma = log_3 2).
For each length-N word satisfying that, compute the least positive realizer
    r_w = least positive residue of  -B_w * 3^{-W_N}  (mod 2^N)
where B_w = sum_{j=1}^{W_N} 3^{W_N-j} * 2^{alpha_j},  alpha_j = pos of j-th 1.

Compare min r_w over the cone vs Weaver's Sturmian bound 2^{N/2-7}.
"""
import sys
from math import ceil, floor, log

GAMMA = log(2) / log(3)  # log_3 2

def req(t):
    """minimum ones-count for rho_t >= 1 at time t: ceil(t*gamma)."""
    return int(ceil(t * GAMMA - 1e-12)) if abs(t * GAMMA - round(t * GAMMA)) > 1e-9 else int(round(t * GAMMA))

def enumerate_cone(N):
    """DFS: yield words (as bit lists) of length N with W_t >= req(t) for all t<=N."""
    words = []
    # state: position t (next bit index), current count w
    # place bits left to right; after placing bit at index i (0-based), prefix length t=i+1, count must be >= req(t)
    reqs = [req(t) for t in range(N + 1)]
    path = [0] * N

    def dfs(i, w):
        # i = next index to fill; w = ones so far in path[0:i]
        if i == N:
            if w >= reqs[N]:
                words.append(tuple(path))
            return
        # try bit 0 then bit 1 (order irrelevant)
        # after choosing bit b at index i, new count w' = w + b, prefix len t = i+1
        for b in (0, 1):
            w2 = w + b
            if w2 >= reqs[i + 1]:
                path[i] = b
                dfs(i + 1, w2)
        path[i] = 0

    dfs(0, 0)
    return words, reqs

def realizer(word, N):
    """least positive residue of -B_w * 3^{-W_N} mod 2^N, in [1, 2^N]."""
    M = 1 << N
    # positions of ones (0-indexed)
    ones = [i for i, b in enumerate(word) if b == 1]
    WN = len(ones)
    # B_w = sum_{j=1}^{WN} 3^{WN-j} * 2^{alpha_j}; alpha_j = ones[j-1]
    B = 0
    p3 = 1
    # compute iteratively: term for j-th one is 3^{WN-j} * 2^{alpha_j}
    # do it mod M to keep small — but B can be reduced mod M since we take residue mod M
    # Actually x ≡ -B * 3^{-WN} (mod M); compute B mod M
    Bmod = 0
    for idx, a in enumerate(ones):
        j = idx + 1
        # 3^{WN-j} * 2^a mod M
        term = pow(3, WN - j, M) * pow(2, a, M) % M
        Bmod = (Bmod + term) % M
    inv = pow(pow(3, WN, M), -1, M)  # 3^{-WN} mod M
    r = (-Bmod * inv) % M
    if r == 0:
        r = M  # least positive element of the 0 class is 2^N itself (even word edge case)
    return r

def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    for N in range(4, Nmax + 1):
        words, reqs = enumerate_cone(N)
        if not words:
            print(f"N={N}: empty cone")
            continue
        minr = None
        minw = None
        maxr = 0
        # also compare: same count but unconstrained words' min realizer (b's prefix)
        for w in words:
            r = realizer(w, N)
            if minr is None or r < minr:
                minr, minw = r, w
            if r > maxr:
                maxr = r
        weaver = 2 ** (N / 2 - 7) if N >= 14 else float('nan')
        # b's own prefix realizer for reference: compute b word prefix
        bword = []
        for t in range(N):
            bword.append(int(ceil((t + 1) * GAMMA - 1e-12)) - int(ceil(t * GAMMA - 1e-12)))
        # ensure b bits are 0/1
        bword = [max(0, min(1, x)) for x in bword]
        rb = realizer(tuple(bword), N)
        print(f"N={N}: cone_words={len(words)}  min_r={minr}  max_r={maxr}  "
              f"weaver_bound~{weaver:.3g}  b_prefix_r={rb}  min_word={''.join(map(str,minw))}")

if __name__ == "__main__":
    main()
