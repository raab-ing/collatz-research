"""erg_birkhoff.py — Birkhoff/discrepancy analysis of a_v = log(g_v+mu_v).
Loads saved mu/g arrays (s=3 has F_3=0 -> word is L-independent mechanical word).
"""
import math
import numpy as np
from erg_mu import LOGLAM, ALPHA

def load(m, s=3):
    mu = np.load(f"mu_sturm_{m}_{s}.npy")
    g = np.load(f"gword_{m}_{s}.npy")
    return mu, g

def aseq(m, s=3):
    mu, g = load(m,s)
    av = np.zeros(m+1)
    for v in range(1, m):
        gv = int(g[v-1])
        av[v] = math.log(gv + mu[v])
    return av, mu, g

if __name__=='__main__':
    for m in [20000, 100000, 400000]:
        av, mu, g = aseq(m,3)
        # centered sum E_v = sum_{i<=v}(a_i - LOGLAM), v=1..m-1
        a_centered = av[1:m] - LOGLAM
        E = np.concatenate([[0], np.cumsum(a_centered)])  # E[v] index v
        print(f"\n=== m={m} ===")
        print("v, E_v, E_v+1.5 log v:")
        for v in [1000,5000,10000,20000,50000,100000,200000,399999]:
            if v < m:
                print(f"  v={v}: E={E[v]:.4f}  E+1.5logv={E[v]+1.5*math.log(v):.4f}")
        # local drift: mean of a_centered over window vs -1.5 log(v)/v prediction
        W = max(2000, m//40)
        print(" windowed mean(a-LOGLAM) vs -1.5logv/v and vs -C/v:")
        for a0 in range(m//2, m-W, W):
            seg = a_centered[a0:a0+W]
            vc = a0+W//2
            pred_log = -1.5*math.log(vc)/vc
            print(f"  v~{vc}: mean={seg.mean():.3e}  -1.5logv/v={pred_log:.3e}  mean*v={seg.mean()*vc:.4f}  mean*v/logv={seg.mean()*vc/math.log(vc):.4f}")
