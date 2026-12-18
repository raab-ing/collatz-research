import sys
sys.setrecursionlimit(100000)

def req(t):
    # min w with 3^w >= 2^t  (exact integer comparison)
    w = 0
    p3 = 1
    p2 = 1
    # compute directly
    while 3**w < 2**t:
        w += 1
    return w

# Precompute req[t] for t up to KMAX via integer powers (fast enough for t<=60)
KMAX = 60
reqs = [0]*(KMAX+1)
p3 = [1]*(KMAX+2)
for i in range(1, KMAX+2):
    p3[i] = p3[i-1]*3
p2 = [1]*(KMAX+1)
for i in range(1, KMAX+1):
    p2[i] = p2[i-1]*2
for t in range(KMAX+1):
    w = 0
    while p3[w] < p2[t]:
        w += 1
    reqs[t] = w

# A word of length k is first-crossing iff:
#   for every proper prefix length L=1..k-1: w_L >= reqs[L]  (i.e. 3^{w_L} >= 2^L)
#   at L=k: w_k <= reqs[k]-1  (i.e. 3^{w_k} < 2^k)
# (reqs[k]-1 is max allowed ones; note 3^{reqs[k]} >= 2^k > 3^{reqs[k]-1} since powers of 3 skip)
# Actually need 3^d < 2^k: d <= reqs[k]-1 works iff 3^{reqs[k]-1} < 2^k which holds since reqs[k] is minimal.

def count_words(k):
    cnt = 0
    # iterative DFS: state (pos, ones). positions 0..k-1; after placing bit at index i, prefix length i+1.
    # constraint for prefix length L (1..k-1): ones_so_far >= reqs[L]
    # final at L=k: ones <= reqs[k]-1
    # pruning: ones_so_far + remaining_positions must be able to reach reqs[k]-1? no - final just needs <= reqs[k]-1, always satisfiable by choosing 0s.
    # Also need ones_so_far <= reqs[k]-1 + (bits already placed can't be undone) -- ones only grow; if ones_so_far > reqs[k]-1 already and remaining all 0 -> w_k = ones_so_far > reqs[k]-1 fail. But we can still add 0s; w_k = final ones = ones_so_far + future ones. To keep w_k <= reqs[k]-1 need future ones <= reqs[k]-1-ones_so_far.
    stack = [(0, 0)]  # (next index to place, ones so far) -- ones so far = w_{pos} after pos bits placed
    while stack:
        pos, w = stack.pop()
        if pos == k:
            if w <= reqs[k]-1:
                cnt += 1
            continue
        # place bit at index pos -> prefix length L = pos+1, ones w+b
        for b in (0, 1):
            w2 = w + b
            L = pos + 1
            if L <= k-1:
                if w2 < reqs[L]:
                    continue
            else:  # L == k
                if w2 > reqs[k]-1:
                    continue
            # additional prune: even taking all remaining as 1, can we stay <= reqs[k]-1? 
            # w2 + (k-1-pos) must be >= ... we need EXISTS completion with final <= reqs[k]-1:
            # max additional ones = k-1-pos (positions pos+1..k-1). If w2 > reqs[k]-1 already -> w_k >= w2 > reqs[k]-1 impossible unless we place 0s - but w_k = w2 + future ones >= w2. So if w2 > reqs[k]-1, dead (already filtered above for L==k; for L<k need check)
            if w2 > reqs[k]-1:
                continue
            stack.append((pos+1, w2))
    return cnt

if __name__ == '__main__':
    for k in range(2, 41):
        print('k=%d count=%d' % (k, count_words(k)), flush=True)
