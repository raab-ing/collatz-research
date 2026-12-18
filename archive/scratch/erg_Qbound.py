"""erg_Qbound.py — check whether Q(m)=logC - m*LOGLAM + 1.5*log(m) is bounded in m.
Uses stored mu arrays to recompute logC quickly via cumulative sum of a_v.
"""
import math
import numpy as np

ALPHA=math.log(3)/math.log(2)
LOGLAM=1.0436328159  # known rate
m=400000
mu=np.load(f"mu_sturm_{m}_3.npy")  # mu[0..m], mu[v] at step v (index offset: mu[v] corresponds to v)
# rebuild g word
L=int(round(m*ALPHA-0.83))
# recompute E_v = min(bitlen(3^{v-1}), L); g_v = E_{v+1}-E_v
# bitlen(3^{v-1}) for v=1..m -> E; but for large v bitlen exceeds L -> E=L const -> g=0 tail?
# Actually the word g_v has finite support? No: g_v in {0,1,2}; E_v=min(bitlen,L).
# For v where bitlen(3^{v-1})>L, E_v=L, so g_v=0 for the tail. But the chain is defined for all m.
# The stored mu was computed with compute_g_word which handles this. Recompute g the same way.
from erg_mu import compute_g_word
g=compute_g_word(m,L)  # g_v for v=1..m-1 (length m-1)
# a_v = log(g_v + mu_v); mu_v indexed: mu[v] for v=1..m-1? check erg_mu indexing
# dp_mu returns lc=logC(m) = sum_{v=1}^{m-1} log(g_v+mu_v). mu array index: mu[v] at position v.
muv=mu[1:m]  # mu_1..mu_{m-1}
h=g[:m-1]+muv  # g_v + mu_v for v=1..m-1
av=np.log(h)
logC=np.cumsum(av)  # logC_partial(k)=sum_{v=1}^{k} a_v ~ log C(k+1)
# resid at "record m" means logC(m) where m is chain length; logC(m)=sum_{v=1}^{m-1}
# build resid for chain-length n: logC(n) = cumsum up to n-1
def resid(n):
    lc=logC[n-2] if n>=2 else 0.0  # sum v=1..n-1 -> index n-2 in cumsum(0-based)
    return lc - n*LOGLAM + 1.5*math.log(n)
# scan n over grid, report windowed min/max of resid
ns=np.arange(1000, m, 9973)
rs=np.array([resid(int(n)) for n in ns])
# windowed envelope
W=20000
print("n_start  resid_min  resid_max  resid_mean")
for st in range(1000, m-W, W):
    seg=rs[(ns>=st)&(ns<st+W)]
    if len(seg): print(f"{st:8d} {seg.min():9.4f} {seg.max():9.4f} {seg.mean():9.4f}")
print(f"overall resid range [{rs.min():.4f},{rs.max():.4f}]  (LOGLAM err contributes ~m*4e-5)")
# NOTE: LOGLAM has ~5e-5 uncertainty -> at m=4e5 that's ~20 drift! Use fitted c1 instead.
# refit c1 from the data itself: logC(m)/m at largest m
print(f"logC(m)/m = {logC[m-2]/m:.7f}  (vs LOGLAM={LOGLAM})")
