# -*- coding: utf-8 -*-
"""zoom_fp3.py — resolve the sub-structure hierarchy inside CF-scale windows.
Key realization: within +-delta_q of x=0, only deeper-convergent orbit points exist.
Their positions in normalized units are delta_{q'}/delta_q for q'>q — a self-similar
hierarchy IF the normalized sub-jump pattern is scale-invariant.
Uses logarithmic binning in |u| to resolve the hierarchy."""
import numpy as np, sys

def load(path,frac0=0.5):
    d=np.load(path)
    z=d['cr'][:,0]+1j*d['ci'][:,0]
    n0=int(len(z)*frac0)
    ns=np.arange(n0,len(z))
    alpha=np.log2(3.0)
    ph=(ns/alpha)%1.0
    return ph,z[n0:],ns

def main(path='data/cst-dense-irr-4M.npz'):
    nu=1-1/np.log2(3.0)
    ph,zv,ns=load(path)
    xc=((ph+0.5)%1.0)-0.5
    print(f'{len(zv)} pts')
    # deeper convergent distances for reference
    def dist(q): return abs(q*nu-round(q*nu))
    refs={q:dist(q) for q in [84,485,1054,2509,1539,2024,569]}
    print('reference distances:',{q:f'{d:.2e}' for q,d in refs.items()})
    print()
    # for scale q=485 window: normalized positions of deeper scales
    print('predicted sub-structure positions in q=485 window (u = x/delta):')
    d485=refs[485]
    for q in [1054,1539,2024,2509]:
        print(f'  u=±{refs[q]/d485:.4f}  (from q={q})')
    print()
    # scan the q=485 window with fine log-radial binning: z as function of log|u|
    for qwin in [485]:
        delta=refs[qwin]
        sel=np.abs(xc)<=delta
        u=xc[sel]/delta; v=zv[sel]
        print(f'q={qwin} window: {sel.sum()} pts')
        # separate sides; bin in log10|u| from -5 to 0
        for side,nam in [(1,'right'),(-1,'left')]:
            us=u*side
            s=us>0
            lu=np.log10(us[s]); vv=v[s]
            print(f'  {nam}: Re(z) in log|u| bins (bin=0.4dex, from u=1 down):')
            row=[]
            for k in range(12):
                lo,hi=-0.4*(k+1),-0.4*k
                b=(lu>=lo)&(lu<hi)
                if b.sum()>2:
                    row.append((10**((lo+hi)/2),vv[b].mean().real,vv[b].mean().imag,b.sum()))
            for um,r,i,c in row:
                print(f'    |u|~{um:.4f}: Re={r:.5f} Im={i:.5f} ({c} pts)')

if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else 'data/cst-dense-irr-4M.npz')
