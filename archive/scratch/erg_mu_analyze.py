"""erg_mu_analyze.py — analyze mu_v structure: phase dependence, convergence."""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)
RHO = 1.0/ALPHA


def load(m, s=3):
    mu = np.load(f"mu_sturm_{m}_{s}.npy")   # length m+1, mu[v] for v=1..m
    g = np.load(f"gword_{m}_{s}.npy")       # length m-1, g[v-1]=g_v for v=1..m-1
    return mu, g


def main():
    m, s = 20000, 3
    mu, g = load(m, s)
    vv = np.arange(1, m+1)
    muv = mu[1:m+1]
    sel = vv >= m//2
    vv = vv[sel]; muv = muv[sel]
    gg = np.array([g[v-1] if v-1 < len(g) else 0 for v in vv])
    ph = (ALPHA*vv) % 1.0
    bins = np.linspace(0,1,21)
    inds = np.digitize(ph, bins)-1
    print("phase-bin mean of mu_v:")
    for b in range(20):
        mask = inds==b
        if mask.sum()>0:
            print(f"  [{bins[b]:.2f},{bins[b+1]:.2f}): mean={muv[mask].mean():.4f} std={muv[mask].std():.4f} n={mask.sum()}")
    for gv in [0,1,2]:
        mask = gg==gv
        if mask.sum()>0:
            print(f"g={gv}: mean mu={muv[mask].mean():.4f} std={muv[mask].std():.4f} n={mask.sum()}")
    print(f"overall mean={muv.mean():.5f} std={muv.std():.5f}")
    print("\nmu_v for v in [m-50,m):")
    for i in range(m-50, m):
        print(f"  v={i} g={g[i-1] if 0<=i-1<len(g) else '-'} mu={mu[i]:.4f} phase={(ALPHA*i)%1:.4f}")


if __name__ == '__main__':
    main()
