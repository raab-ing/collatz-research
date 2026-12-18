# -*- coding: utf-8 -*-
"""covtest_analysis.py — fine-structure covariance test for the invariant section.
Extracts jump sizes at orbit indices k=1..40 by two-sided extrapolation,
computes the fine-structure sequence, tests renormalization covariance."""
import numpy as np

def load(path='data/section-dense-covtest.npz'):
    d=np.load(path)
    o=np.argsort(d['x'])
    return d['x'][o],d['z'][o]

RHO=np.log2(4/3)
X1=None  # determined from data

def find_jumps(xs,zs,x1,nk=40):
    """for each orbit index k, locate samples bracketing x=(x1+k rho) mod 1,
    extrapolate both sides linearly, measure size."""
    out=[]
    for k in range(nk):
        xt=(x1+k*RHO)%1.0
        # nearest samples left and right in circular sense
        # use indices in sorted array with wraparound
        pos=np.searchsorted(xs,xt)
        # left: previous samples, right: next
        li=(pos-1)%len(xs);ri=pos%len(xs)
        # collect small windows for linear extrapolation
        nl=6;nr=6
        lis=[(li-i)%len(xs) for i in range(nl)]
        ris=[(ri+i)%len(xs) for i in range(nr)]
        xl=np.array([xs[i] for i in lis]);zl=np.array([zs[i] for i in lis])
        xr=np.array([xs[i] for i in ris]);zr=np.array([zs[i] for i in ris])
        # unwrap x near xt
        xl=xt+(xl-xt+0.5)%1.0-0.5
        xr=xt+(xr-xt+0.5)%1.0-0.5
        # require the windows close to the jump
        if abs(xl[0]-xt)>0.005 or abs(xr[0]-xt)>0.005:
            out.append((k,xt,None,None));continue
        cl=np.polyfit(xl,zl,1);cr=np.polyfit(xr,zr,1)
        zl0=np.polyval(cl,xt);zr0=np.polyval(cr,xt)
        size=zl0-zr0  # sign convention: drop size positive
        out.append((k,xt,size,(cl[0],cr[0])))
    return out

def main():
    xs,zs=load()
    # x1: position of largest first-difference
    dz=np.abs(np.diff(zs))
    x1=xs[np.argmax(dz)]
    print(f'x1 = {x1:.8f}')
    res=find_jumps(xs,zs,x1)
    print()
    print('k   xjump       size        1/size      recip-increment')
    prev=None
    rows=[]
    for k,xt,size,slopes in res:
        if size is None: continue
        inv=1/size if size else 0
        inc=inv-prev if prev is not None else 0
        rows.append((k,xt,size,inv,inc))
        print(f'{k:3d} {xt:.6f}  {size:+.6f}  {inv:9.3f}   {inc:+.3f}')
        prev=inv
    # fine structure: subtract linear law, examine residual sequence
    ks=np.array([r[0] for r in rows]);invs=np.array([r[3] for r in rows])
    a,b=np.polyfit(ks,invs,1)
    fitlin=np.polyval([a,b],ks)
    resid=invs-fitlin
    print()
    print(f'linear reciprocal fit: 1/size ~ {a:.4f} k + {b:.4f}')
    print('fine-structure residuals (1/size minus linear), indexed by k:')
    print(' '.join(f'{r:+.2f}' for r in resid))
    print()
    print('renormalized-index covariance: hits in [0,rho) and their fine structure')
    hits=[]
    kr=0
    for i,(k,xt,size,inv,inc) in enumerate(rows):
        if xt<RHO:
            hits.append((k,kr,xt,size,resid[i] if i<len(resid) else 0))
            kr+=1
    print('korig kren  resid — does resid sequence in kren reproduce scaled pattern?')
    for k,kr_,xt,size,r in hits[:16]:
        print(f'  {k:3d}  {kr_:2d}   {r:+.2f}')

if __name__=='__main__':
    main()
