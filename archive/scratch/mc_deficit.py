"""mc_deficit.py — verify the t-u <= n_2 support constraint; Sturmian positivity time.

Claim: for product P = A_{g_L}...A_{g_1} (L factors, n_2 = #{g_j=2}),
P[t,u] = 0 whenever t - u > n_2   (and t,u in 0..K, t>=1 rows... check boundary).
Equivalently support(P) subseteq {(t,u): t <= u + n_2}.
For strict positivity need n_2 >= K (since max t-u = K-0 = K... check t=K,u=0).
"""
import numpy as np
from mc_tp import build_A
from mc_build import sturmian_g

def support(M):
    return (M > 0)

if __name__ == '__main__':
    # 1) verify constraint on random words
    rng = np.random.default_rng(0)
    K = 6
    A = {1: build_A(1,K), 2: build_A(2,K)}
    ok = True
    for trial in range(300):
        L = int(rng.integers(1, 30))
        word = rng.integers(1, 3, size=L)
        n2 = int((word==2).sum())
        P = np.eye(K+1)
        for g in word:
            P = P @ A[int(g)]
        S = support(P)
        # check: any (t,u) with t-u > n2 must be zero
        for t in range(K+1):
            for u in range(K+1):
                if t - u > n2 and S[t,u]:
                    ok = False
                    print("VIOLATION", t,u,n2,L,word)
    print("constraint t-u<=n2 holds on 300 random words:", ok)

    # 2) Sturmian word: for each prefix length L, is product strictly positive?
    #    and minimal L (over all factors?) such that positive.
    for K in (4, 6, 8, 10, 12):
        g = sturmian_g(200000)
        A1, A2 = build_A(1,K), build_A(2,K)
        # sliding window of products: iterate and record when current product (reset each window)
        # Instead: for a set of start positions, compute product over window [s, s+L)
        # cheaper: prefix products P_v = A_{g_v}...A_{g_1}; product over window = P_{s+L} P_s^{-1}? not invertible-safe.
        # Just do: for window length L, sample many start positions.
        for L in (K, int(1.5*K), 2*K, int(2.5*K), 3*K):
            if L > 5000: continue
            minpos = 0; tested = 0; allpos = True
            # test windows starting every ~L/2 up to some budget
            starts = range(0, 60000, max(1, L//2))
            for s in starts:
                M = np.eye(K+1)
                for v in range(s, s+L):
                    M = M @ (A1 if g[v]==1 else A2)
                tested += 1
                if M.min() <= 0:
                    allpos = False
                    break
            print(f"K={K} L={L}: all sampled Sturmian windows strictly positive = {allpos} (tested {tested})")
        print()
