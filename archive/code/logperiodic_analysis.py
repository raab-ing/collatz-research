"""Log-periodicity / renormalization analysis of dense scan series.

Theory: boundary lane height h_n = alpha*(floor(n/alpha)+1) - n is a rotation
orbit sequence. The characteristic Phi(n) of the memory distribution is
modulated by the boundary environment. If the irrational ensemble
renormalizes through CF scales, the correction increments should oscillate
in log n with organization at CF convergent scales — unlike rational shadows
whose increments sit flat at exponent exactly 2.

Steps: load npz, extract Phi(n) per offset, compute increments, local
exponents in sliding windows, analyze structure vs log n, compare irr vs rat.
"""
import numpy as np, math, sys, json

ALPHA=math.log2(3.0)

def load(fn):
    d=np.load(fn)
    return d['cr'],d['ci'],d['pb'],d['mw']

def series(cr,ci,pb,mw,off,nmin=2000):
    n=np.arange(len(cr))
    z=cr[:,off]+1j*ci[:,off]
    good=(~np.isnan(z.real))&(pb[:,off]>1e-9)&(n>=nmin)
    return n[good],z[good],pb[good,off]

def increments(n,z):
    dz=np.diff(z)
    dn=np.diff(n)
    return n[1:],dz

def local_exponent(n,dz,win_log=0.35):
    """exponent of increment decay in sliding log-windows.
    For delta ~ n^{-g-1}-ish increments of a correction ~ n^{-g}: exponent measured
    as -d log|dz| / d log n gives g+1 for the increment of correction... but we
    report the raw decay exponent of |dz| consistently for irr and rat."""
    out=[]
    lgn=np.log(n.astype(float))
    for i in range(len(n)):
        lo=math.exp(lgn[i]-win_log/2); hi=math.exp(lgn[i]+win_log/2)
        m=(n>=lo)&(n<=hi)
        if m.sum()<6: continue
        x=np.log(n[m].astype(float)); y=np.log(np.abs(dz[m])+1e-300)
        A=np.vstack([x,np.ones_like(x)]).T
        sol,_,_,_=np.linalg.lstsq(A,y,rcond=None)
        out.append((n[i],-sol[0],m.sum()))
    return out

def boundary_heights(nmax):
    """height of boundary lane in memory units: alpha*(floor(n/alpha)+1) - n"""
    n=np.arange(nmax)
    w=np.floor(n/ALPHA)+1
    return w*ALPHA-n

if __name__=='__main__':
    irr=load('data/cst-dense-irr.npz')
    rat=load('data/cst-dense-rat19-12.npz')
    off=int(sys.argv[1]) if len(sys.argv)>1 else 2
    for name,data in (('irr',irr),('rat19/12',rat)):
        cr,ci,pb,mw=data
        n,z,p=series(cr,ci,pb,mw,off)
        print(f'{name} off{off}: {len(n)} points n {n[0]}..{n[-1]}, median pb {np.median(p):.4f}')
        print(f'  Phi(nmax-1)={z[-2]:.6f}  Phi(nmax)={z[-1]:.6f}')
