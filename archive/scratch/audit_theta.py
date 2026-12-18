"""Compute Theta_n(x,y) = sum_{i>=1} ell_n(i) [B(x-ip)+B(y+ip)]
at record pins, to check |Theta_n| = O(1/n) as claimed in (S10).

ell_n(i) = i^{-3/2} [1_{i<=n/2}(1-i/n)^{-3/2} - 1]
B(t) = 1/2 - {t}

Record (k,d), gap s: L=k-1-s, w0=d-2, n=L.
x = 0 (bridge start), y = w0 - L*rho = x_L.
y_* = x_s^* = rho(s+1)-2, delta = {k rho} (one-sided record, eps=-1).
"""
import math
import numpy as np

ALPHA = math.log2(3.0)
rho = 1.0 / ALPHA

def B(t):
    return 0.5 - (t - np.floor(t))

def ell_n(i, n):
    i = np.asarray(i, dtype=np.float64)
    out = np.empty_like(i)
    m1 = i <= n / 2
    out[m1] = i[m1] ** -1.5 * ((1 - i[m1] / n) ** -1.5 - 1)
    out[~m1] = -i[~m1] ** -1.5
    return out

def theta_n(x, y, n, I=3_000_000):
    # sum i=1..I in chunks
    total = 0.0
    chunk = 500_000
    for start in range(1, I + 1, chunk):
        i = np.arange(start, min(start + chunk, I + 1), dtype=np.float64)
        w = ell_n(i, n)
        total += float(np.sum(w * (B(x - i * rho) + B(y + i * rho))))
    return total

def upper_records(max_weight, max_length):
    rows = []; best = None
    for weight in range(1, max_weight + 1):
        length = math.ceil(weight * ALPHA)
        if length <= weight * ALPHA: length += 1
        eps = length - weight * ALPHA
        if best is None or eps < best:
            best = eps; rows.append({'weight': weight, 'length': length, 'eps': eps})
    return [r for r in rows if r['length'] <= max_length]

recs = {r['length']: r for r in upper_records(400, 600)}
# test records with s=3 (largest L) and s=15 (smallest L)
for k in (149, 233, 317, 401, 485):
    d = recs[k]['weight']
    for s in (3, 15):
        L = k - 1 - s
        w0 = d - 2
        y = w0 - L * rho
        n = L
        th = theta_n(0.0, y, n, I=2_000_000)
        delta = (k * rho) % 1.0
        print(f"k={k} s={s} L={L} delta={{krho}}={delta:.3e}  Theta_n={th:+.6e}  "
              f"|Th|*n={abs(th)*n:.4f}  1/n={1/n:.2e}  delta/sqrtN={delta/math.sqrt(k):.2e}")
