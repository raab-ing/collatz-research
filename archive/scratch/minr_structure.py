"""Structure of min_r achievers in the dominating cone.

For each N, enumerate dominating words (W_t >= ceil(t*gamma)), compute r_W,
and for the words with smallest r_W report:
  - bubble profile e_t = W_t - floor(t*gamma), max bubble H, argmax
  - Hamming distance to mechanical word b
  - whether the achiever is 'tight' (small bubble) or 'loose'

Question: do small realizers come from near-b words (Weaver-reachable) or
far-from-b words (Weaver-inapplicable)?
"""
import sys
from math import ceil, floor, log

GAMMA = log(2) / log(3)

def req(t):
    x = t * GAMMA
    r = round(x)
    if abs(x - r) < 1e-9:
        return int(r)
    return int(ceil(x - 1e-12))

def mech_bits(N):
    """mechanical/Sturmian word b, slope gamma: b_t = ceil((t+1)g)-ceil(t*g)? 
    Use floor((t+1)g)-floor(tg) variant; density gamma."""
    # lower mechanical word: b_t = floor((t+1)*g) - floor(t*g)  gives density g
    return [int(floor((t + 1) * GAMMA + 1e-12)) - int(floor(t * GAMMA + 1e-12))
            for t in range(N)]

def enumerate_cone(N):
    reqs = [req(t) for t in range(N + 1)]
    path = [0] * N
    words = []
    def dfs(i, w):
        if i == N:
            if w >= reqs[N]:
                words.append(tuple(path))
            return
        for b in (0, 1):
            w2 = w + b
            if w2 >= reqs[i + 1]:
                path[i] = b
                dfs(i + 1, w2)
        path[i] = 0
    dfs(0, 0)
    return words

def realizer(word, N):
    M = 1 << N
    ones = [i for i, b in enumerate(word) if b == 1]
    WN = len(ones)
    Bmod = 0
    for idx, a in enumerate(ones):
        j = idx + 1
        Bmod = (Bmod + pow(3, WN - j, M) * pow(2, a, M)) % M
    inv = pow(pow(3, WN, M), -1, M)
    r = (-Bmod * inv) % M
    return r if r != 0 else M

def bubble(word, N):
    w = 0; H = 0; arg = 0; prof = []
    for t in range(1, N + 1):
        w += word[t - 1]
        e = w - int(floor(t * GAMMA + 1e-12))
        prof.append(e)
        if e > H: H, arg = e, t
    return H, arg, prof

def hamming(word, b):
    return sum(1 for x, y in zip(word, b) if x != y)

def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    for N in range(6, Nmax + 1):
        words = enumerate_cone(N)
        if not words: continue
        b = mech_bits(N)
        scored = []
        for w in words:
            r = realizer(w, N)
            H, arg, _ = bubble(w, N)
            hd = hamming(w, b)
            scored.append((r, H, hd, arg, w))
        scored.sort(key=lambda x: x[0])
        minr = scored[0][0]
        # all words achieving min r (or within small set)
        top = [s for s in scored if s[0] <= minr * 4][:4]
        print(f'N={N:2d} cone={len(words):7d} min_r={minr:12d} 2^(N/2-7)={2**(N/2-7):10.3g}')
        for r, H, hd, arg, w in top:
            print(f'    r={r:12d} H={H}@{arg} hamm={hd} w={"".join(map(str,w))}')

if __name__ == '__main__':
    main()
