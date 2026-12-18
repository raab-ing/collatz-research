"""frequency-response of the correction coefficients — perturbation structure test"""
import numpy as np, csv, glob

def series(fn,s=3):
    rows=[]
    with open(fn) as f:
        for r in csv.DictReader(f):
            try:
                if int(r['gap_sum'])==s:
                    rows.append((int(r['prefix_length']),complex(float(r['char_real']),float(r['char_imag']))))
            except ValueError: pass
    return sorted(rows)

def fit(pts,lo,hi):
    sel=[(n,z) for n,z in pts if lo<=n<=hi]
    n=np.array([x[0] for x in sel],float); z=np.array([x[1] for x in sel])
    X=np.column_stack([np.ones_like(n),1/n,1/n**2])
    coef,_,_,_=np.linalg.lstsq(X,z,rcond=None)
    return coef

files=sorted(glob.glob('data/cst-freq-*.csv'))
print('freq        L                    c1                      c2')
data=[]
for fn in files:
    fstr=fn.split('cst-freq-')[1].replace('.csv','')
    parts=fstr.split('_')
    freq=float(parts[0]+'.'+parts[1]) if len(parts)>1 else float(fstr)
    pts=series(fn)
    nmax=pts[-1][0]
    c=fit(pts,nmax//3,nmax)
    data.append((freq,c))
    print(f'{freq:.6f}  {c[0].real:+.6f}{c[0].imag:+.6f}i  {c[1].real:+.4f}{c[1].imag:+.4f}i  {c[2].real:+.2f}{c[2].imag:+.2f}i')
data.sort()
print()
print('linear-response test: c1/freq and c2/freq ratios (constant => linear analytic response)')
for freq,c in data:
    print(f'  freq {freq:.6f}: c1/freq re {c[1].real/freq:+.2f} im {c[1].imag/freq:+.2f}   c2/freq re {c[2].real/freq:+.2f} im {c[2].imag/freq:+.2f}')
print()
print('scaling test: log|c1| vs log freq slope (1.0=linear, 0.5=sqrt singular)')
lf=[(np.log(f),np.log(abs(c[1])),np.log(abs(c[0]-1))) for f,c in data if abs(c[1])>1e-9]
if len(lf)>2:
    x=np.array([v[0] for v in lf]); y=np.array([v[1] for v in lf])
    sl=np.polyfit(x,y,1)[0]
    print(f'  c1 scaling exponent: {sl:.3f}')
    y2=np.array([v[2] for v in lf])
    sl2=np.polyfit(x,y2,1)[0]
    print(f'  (L-1) scaling exponent: {sl2:.3f}')
