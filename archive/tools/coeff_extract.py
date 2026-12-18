"""High-precision extraction of correction-expansion coefficients from scan series.
Fits Phi_inf + c1/n + c2/n^2 + c3/n^3 over tail windows with cross-window error bars.
Designed for DD scan CSVs (noise floor ~1e-31) — fitting error dominates."""
import numpy as np, csv, sys

def series(fn, col_re='char_real', col_im='char_imag', s=3):
    rows=[]
    with open(fn) as f:
        for r in csv.DictReader(f):
            try:
                if int(r['gap_sum'])==s:
                    rows.append((int(r['prefix_length']),
                                 complex(float(r[col_re]),float(r[col_im]))))
            except (ValueError,KeyError): pass
    return sorted(rows)

def mem_series(fn, s=3):
    rows=[]
    with open(fn) as f:
        for r in csv.DictReader(f):
            try:
                if int(r['gap_sum'])==s:
                    rows.append((int(r['prefix_length']),float(r['mean_memory'])))
            except (ValueError,KeyError): pass
    return sorted(rows)

def fit_terms(pts,lo,hi,nterms):
    sel=[(n,z) for n,z in pts if lo<=n<=hi]
    n=np.array([x[0] for x in sel],float)
    z=np.array([x[1] for x in sel])
    cols=[np.ones_like(n)]+[1/n**p for p in range(1,nterms)]
    X=np.column_stack(cols)
    coef,_,_,_=np.linalg.lstsq(X,z,rcond=None)
    pred=X@coef
    rms=float(np.sqrt(np.mean(np.abs(z-pred)**2)))
    return coef,rms,len(sel)

def extract(pts,nterms=4,fr=(0.2,0.3,0.4,0.5),label=''):
    nmax=pts[-1][0]
    print(f'{label}: extraction to n={nmax}, {nterms-1} correction terms')
    results=[]
    for f in fr:
        c,rms,m=fit_terms(pts,f*nmax,nmax,nterms)
        results.append(c)
        terms=' '.join(f'{v:+.8f}' if isinstance(v,float) else f'({v.real:+.6f}{v.imag:+.6f}i)' for v in c[:3])
        print(f'   [{f}n,n] ({m} pts) rms {rms:.1e}: {terms}')
    # error estimate: spread of L across windows
    Ls=np.array([c[0] for c in results])
    spread=np.abs(Ls-Ls.mean()).max()
    print(f'   L spread across windows: {spread:.2e}')
    return results
