"""mc_build.py — build L_1, L_2 on augmented survival space St=(S0=1,S1..SK).

Row/col indexing 0..K.  (L_g x)[t] = sum_{u >= max(t-g+1,0)} x[u]  for t>=1,
(L_g x)[0] = x[0].
Check: (L_g S)[t] for t-g+1<=0 equals 1 + sum_{u>=1} S(u) = J_S(0).
"""
import numpy as np

def build_L(g, K):
    M = np.zeros((K+1, K+1))
    M[0, 0] = 1.0
    for t in range(1, K+1):
        lo = max(t - g + 1, 0)
        for u in range(lo, K+1):
            M[t, u] = 1.0
    return M

def sturmian_g(m, alpha=None):
    """g_v for v=1..m (1-indexed array [0..m-1] = g_1..g_m)."""
    if alpha is None:
        alpha = np.log(3.0)/np.log(2.0)
    v = np.arange(1, m+1, dtype=np.float64)
    phi = (alpha*(v-1.0)) % 1.0
    return (phi >= 2.0 - alpha).astype(np.int64) + 1

if __name__ == '__main__':
    K = 5
    for g in (1, 2):
        M = build_L(g, K)
        print(f"L_{g} (K={K}):")
        print(M.astype(int))
        print()
    # sanity: apply to S = survival of a pmf, compare with advSv
    K2 = 6
    S = np.array([1.0, 0.9, 0.7, 0.5, 0.3, 0.15, 0.05])  # S(0)=1,S(1..6)
    for g in (1, 2):
        M = build_L(g, K2)
        out = M @ S
        # direct: J_S(a)
        J = np.zeros(K2+2)
        J[0] = 1.0 + S[1:].sum()
        suff = 0.0
        for a in range(K2, 0, -1):
            suff += S[a]
            J[a] = suff
        Z = g + S[1:].sum()
        direct = np.zeros(K2+1)
        direct[0] = 1.0
        for t in range(1, K2+1):
            a = t - g + 1
            aa = max(a, 0)
            aa = min(aa, K2+1)
            val = J[aa] if aa <= K2 else 0.0
            direct[t] = val / Z
        print(f"g={g}: mat/Z={out/Z} vs direct={direct}")
        print("max diff:", np.max(np.abs(out/Z - direct)))
