"""Proper CF-convergence analysis: refit correction expansions per convergent
with error estimates via window-shifting, compare to irrational endpoint."""
import numpy as np, csv, sys

def load_scan(fn):
    rows=[]
    with open(fn) as f:
        for r in csv.DictReader(f):
            try:
                rows.append(dict(k=int(r['length']),s=int(r['gap_sum']),
                                 pos=int(r['prefix_length']),w=int(r['prefix_weight']),
                                 cr=float(r['char_real']),ci=float(r['char_imag']),
                                 prob=float(r['exact_weight_probability'])))
            except ValueError: pass
    return rows

# for each convergent scan: use s=3 rows (dominant), fit cr + i ci = L + c1/n + c2/n^2
# over sliding windows; report stability of L as window end extends
def series(rows,s=3):
    pts=sorted([(r['pos'],complex(r['cr'],r['ci'])) for r in rows if r['s']==s])
    return pts

def fit_L(pts,lo,hi):
    sel=[(n,z) for n,z in pts if lo<=n<=hi]
    if len(sel)<4: return None
    n=np.array([x[0] for x in sel],float)
    z=np.array([x[1] for x in sel])
    X=np.column_stack([np.ones_like(n),1/n,1/n**2])
    coef,_,_,_=np.linalg.lstsq(X,z,rcond=None)
    return coef  # L, c1, c2

files={
 (19,12):'data/cst-ratexact-19-12-long.csv',
 (84,53):'data/cst-ratexact-84-53.csv',
 (1054,665):'data/cst-ratexact-1054-665-clean.csv',
}
out={}
for conv,fn in files.items():
    try:
        rows=load_scan(fn)
    except FileNotFoundError:
        print(f'{conv}: file missing ({fn})'); continue
    pts=series(rows)
    if len(pts)<6:
        print(f'{conv}: only {len(pts)} s=3 points'); continue
    nmax=pts[-1][0]
    # window-stability: fit over [nmax/4, nmax], [nmax/3,nmax], [nmax/2,nmax] etc
    Ls=[]
    for frac in (0.2,0.3,0.4,0.5):
        c=fit_L(pts,frac*nmax,nmax)
        if c is not None: Ls.append((frac,c[0],c[1],c[2]))
    out[conv]=(pts,Ls,nmax)
    print(f'{conv[0]}/{conv[1]}: {len(pts)} s=3 points to n={nmax}')
    for frac,L,c1,c2 in Ls:
        print(f'   window [{frac}n,n]: L = {L.real:+.5f}{L.imag:+.5f}i  c1 = {c1.real:+.3f}{c1.imag:+.3f}i')
