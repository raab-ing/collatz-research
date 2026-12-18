"""Analyze pinned.npz: does y = C(t,w0)*t^1.5/mu^t collapse to a profile G(x)?
Check t-convergence and x-dependence, and correlation with frac(t*rho).
"""
import numpy as np, math

d = np.load('scratch/gf_route/pinned.npz')
t, x, y, Bnorm = d['t'], d['x'], d['y'], d['Bnorm']
rho = float(d['rho']); mu = float(d['mu']); MAXL = int(d['MAXL'])
print(f'MAXL={MAXL} nrec={len(t)} rho={rho:.12f}')

# x range present
print('x range:', x.min(), x.max())

# 1) For a few fixed "clearance classes", track y vs t.
# x = w0 - t*rho ; w0 integer => x = j + (minw[t]-t*rho) = j + 1 - frac(t*rho)
# so x mod 1 = 1 - frac(t*rho)  (in (0,1)). Group by j = floor(x) and frac part.
# Instead: look at y for the SMALLEST x at each t (j=0, boundary-hugging endpoint)
j0 = x < 1.0
print(f'\nrecords with x<1: {j0.sum()}')
# For each t take the min-x record (closest to boundary)
import collections
by_t = collections.defaultdict(list)
for i in range(len(t)):
    by_t[int(t[i])].append((x[i], y[i]))

# convergence check: for fixed j=floor(x), does y stabilize with t?
print('\n=== y vs t for fixed j=floor(x), frac(x) free ===')
for j in [0,1,2,3,5,8,12,20,30,50,70]:
    # collect (t, fracx, y) with floor(x)==j
    sel = [(tt, xx - j, yy) for tt, xx, yy in zip(t, x, y) if int(np.floor(xx))==j]
    if not sel: continue
    sel.sort()
    # bin by t into quarters
    ts = np.array([s[0] for s in sel]); fr = np.array([s[1] for s in sel]); yy = np.array([s[2] for s in sel])
    line = f'j={j:3d} n={len(sel):5d}  y-range=[{yy.min():.3f},{yy.max():.3f}]'
    # mean y in t-bins
    bins = [(t.min(), t.min()+(t.max()-t.min())*f/4) for f in (0,1,2,3)]
    means=[]
    for lo,hi in bins:
        m=(ts>=lo)&(ts<hi)
        means.append(yy[m].mean() if m.any() else float('nan'))
    line += '  t-quarter means=' + ','.join(f'{v:.3f}' for v in means)
    print(line)

# 2) Does y depend on frac(x) (i.e. distance above the integer lattice)?
print('\n=== y vs frac(x) within j=0..3, large t ===')
big = t > 0.7*MAXL
for j in [0,1,2,3]:
    sel = [(xx-np.floor(xx), yy) for xx, yy in zip(x[big], y[big]) if int(np.floor(xx))==j]
    if len(sel)<10: continue
    fr = np.array([s[0] for s in sel]); yy=np.array([s[1] for s in sel])
    # correlation
    c = np.corrcoef(fr, yy)[0,1]
    print(f'j={j}: n={len(sel)} corr(fracx,y)={c:+.3f}  ymean={yy.mean():.3f} ystd={yy.std():.3f}')

# 3) x-profile: bin all large-t records by x (fine bins), mean y
print('\n=== G(x) profile: mean y in x-bins, t>0.7MAXL ===')
xb = x[big]; yb = y[big]
bins = np.arange(0, xb.max()+0.5, 1.0)
for i in range(len(bins)-1):
    m = (xb>=bins[i])&(xb<bins[i+1])
    if m.sum()>5:
        print(f'  x in [{bins[i]:.1f},{bins[i+1]:.1f}): n={m.sum():5d} mean_y={yb[m].mean():.4f} std={yb[m].std():.4f}')

# finer bins for small x
print('\n=== fine x-bins [0,8] ===')
bins = np.arange(0, 8.5, 0.5)
for i in range(len(bins)-1):
    m = (xb>=bins[i])&(xb<bins[i+1])
    if m.sum()>5:
        print(f'  x in [{bins[i]:.2f},{bins[i+1]:.2f}): n={m.sum():5d} mean_y={yb[m].mean():.4f} std={yb[m].std():.4f}')
