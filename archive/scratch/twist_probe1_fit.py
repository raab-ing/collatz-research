"""R1d probe 1: extract Phi_{k,s}=D/C from ext2 scan, fit L_s and K_s,
compute certificate weights w_s and budget sum_s |w_s| K_s.

Model: Phi_{k,s} = L_s + K_s/L + O(L^{-2})   (L = k-1-s ~ k).
Fit over the largest records; also report |Phi-L_s|*k uniformity.
"""
import csv, math, cmath, json

ALPHA = math.log2(3.0)
rho = 1.0 / ALPHA

def psi_exact(s):
    modulus = 2**(s + 1)
    inv27 = pow(27, -1, modulus)
    total = 0j
    for g2 in range(1, s):
        residue = ((2**s + 3 * 2**g2 + 9) * inv27) % modulus
        total += cmath.exp(-2j * math.pi * residue / modulus)
    return total / (s - 1)

# ---- load scan ----
rows = list(csv.DictReader(open('data/cst-memory-family-scan-ext2.csv')))
# organize: (k,s) -> (L, w0, phi)
data = {}
for r in rows:
    try:
        k = int(r['length']); s = int(r['gap_sum'])
        L = int(r['prefix_length']); w0 = int(r['prefix_weight'])
        phi = complex(float(r['char_real']), float(r['char_imag']))
    except (ValueError, KeyError):
        continue
    if math.isnan(phi.real):
        continue
    data[(k, s)] = (L, w0, phi)

ks = sorted({k for (k, s) in data})
print('records in scan:', len(ks), 'k range', ks[0], '..', ks[-1])

# ---- per-s fit over largest N records ----
N = 8   # use last N records for asymptotic fit
kfit = ks[-N:]
print('fit records:', kfit)

results = {}
for s in range(3, 16):
    pts = []
    for k in kfit:
        if (k, s) in data:
            L, w0, phi = data[(k, s)]
            pts.append((L, phi))
    if len(pts) < 3:
        continue
    # linear fit phi = Ls + Ks/L  (complex least squares, 2 params)
    # solve normal equations for complex: minimize sum |phi - (a + b/L)|^2
    # -> a = mean(phi - b/L); iterate: use exact 2x2 solve on real/imag jointly
    xs = [1.0 / L for (L, _) in pts]
    ys = [p for (_, p) in pts]
    n = len(xs)
    sx = sum(xs); sxx = sum(x * x for x in xs); sy = sum(ys); sxy = sum(x * y for x, y in zip(xs, ys))
    # complex LS: [sxx sx; sx n] [b;a] = [sxy; sy]  (b=Ks, a=Ls)
    det = sxx * n - sx * sx
    b = (sxy * n - sx * sy) / det
    a = (sxx * sy - sx * sxy) / det
    # residual check on the 3 largest
    res3 = [abs(y - (a + b / L)) * L for (L, y) in pts[-3:]]
    results[s] = {'Ls': a, 'Ks': b, 'resid_L': res3, 'npts': n}
    print(f's={s:2d}  Ls={a.real:+.6f}{a.imag:+.6f}i  |Ls|={abs(a):.4f}  '
          f'Ks={b.real:+.2f}{b.imag:+.2f}i  |Ks|={abs(b):.2f}  resid*L={max(res3):.3f}')

# ---- uniform bound |Phi - Ls|*k over ALL records ----
print('\n--- uniform |Phi-Ls|*k over all records (using fitted Ls) ---')
for s in range(3, 16):
    if s not in results:
        continue
    Ls = results[s]['Ls']
    worst = 0.0; worstk = None
    vals = []
    for k in ks:
        if (k, s) in data:
            L, w0, phi = data[(k, s)]
            dev = abs(phi - Ls) * k
            vals.append(dev)
            if dev > worst:
                worst = dev; worstk = k
    print(f's={s:2d}  max|Phi-Ls|*k = {worst:7.2f} at k={worstk}   '
          f'mean={sum(vals)/len(vals):7.2f}  n={len(vals)}')

# ---- certificate weights ----
print('\n--- weights w_s = (s-1) R(s) psi_exact(s) ---')
ratios = json.load(open('data/cst-harmonic-ratios-exact.json'))
weights = {}
for s in range(3, 16):
    R = rho**2 * (1 - rho)**(s - 2) * ratios[str(s)]
    w = (s - 1) * R * psi_exact(s)
    weights[s] = w
    print(f's={s:2d}  R={R:.5f}  |psi|={abs(psi_exact(s)):.5f}  |w_s|={abs(w):.5f}  arg/pi={cmath.phase(w)/math.pi:+.4f}')

sumw = sum(abs(weights[s]) for s in weights)
print(f'sum_s |w_s| = {sumw:.5f}')

# budget with empirical K_s = |Ks| from fit, and uniform-max variant
for label, Kfun in [
    ('asymptotic |Ks|', lambda s: abs(results[s]['Ks'])),
]:
    C = sum(abs(weights[s]) * Kfun(s) for s in weights if s in results)
    print(f'sum_s |w_s| K_s  [{label}] = {C:.2f}   (C_max ~ 2e5 at gamma=1)')

# uniform-max K per s (sup over records of |Phi-Ls|*k)
print('\n--- budget with uniform-max K_s ---')
C = 0.0
for s in range(3, 16):
    if s not in results:
        continue
    Ls = results[s]['Ls']
    Kmax = max(abs(data[(k, s)][2] - Ls) * k for k in ks if (k, s) in data)
    C += abs(weights[s]) * Kmax
    print(f's={s:2d}  Kmax={Kmax:7.2f}  |w_s|={abs(weights[s]):.5f}  contrib={abs(weights[s])*Kmax:7.2f}')
print(f'TOTAL sum_s |w_s| Kmax_s = {C:.2f}')

json.dump({str(s): {'Ls_re': results[s]['Ls'].real, 'Ls_im': results[s]['Ls'].imag,
                    'Ks_re': results[s]['Ks'].real, 'Ks_im': results[s]['Ks'].imag}
           for s in results}, open('scratch/twist_Ls_Ks.json', 'w'), indent=1)
print('\nsaved scratch/twist_Ls_Ks.json')
