# -*- coding: utf-8 -*-
"""jump_law_Kindep.py — K-independence test of the discontinuity size law.

RENORMALIZATION_PROGRAM sec.13 OPEN item: 'K-independence of the law parameters
(slope/shift) not yet tested.'  The law size(k) ~ 1/(a (k+k0))^2 was measured on
section-k600.npz (a~0.628, k0~12.19).  Extract jump sizes at orbit indices
k=0..NK on section data at several K, fit sqrt(1/size) ~ a*(k+k0), compare (a,k0).
If K-independent -> thermodynamic-limit structural law; if drifts -> truncation.
"""
import numpy as np, sys, glob, os
RHO=np.log2(4/3)

def load(path):
    d=np.load(path); return d['x'],d['z']

def find_x1(xs,zs):
    # first jump = largest |dz| location (orbit position x1)
    dz=np.abs(np.diff(zs))
    return xs[np.argmax(dz)]

def find_jumps(xs,zs,x1,nk=40):
    """two-sided linear extrapolation at each orbit position x1+k*rho (mod 1)."""
    out=[]
    for k in range(nk):
        xt=(x1+k*RHO)%1.0
        pos=np.searchsorted(xs,xt)
        li=(pos-1)%len(xs);ri=pos%len(xs)
        nl=6;nr=6
        lis=[(li-i)%len(xs) for i in range(nl)]
        ris=[(ri+i)%len(xs) for i in range(nr)]
        xl=np.array([xs[i] for i in lis]);zl=np.array([zs[i] for i in lis])
        xr=np.array([xs[i] for i in ris]);zr=np.array([zs[i] for i in ris])
        xl=xt+(xl-xt+0.5)%1.0-0.5
        xr=xt+(xr-xt+0.5)%1.0-0.5
        if abs(xl[0]-xt)>0.01 or abs(xr[0]-xt)>0.01:
            out.append((k,None));continue
        cl=np.polyfit(xl,zl,1);cr=np.polyfit(xr,zr,1)
        size=abs(np.polyval(cl,xt)-np.polyval(cr,xt))
        out.append((k,size))
    return out

def analyze(path,nk=40):
    xs,zs=load(path); o=np.argsort(xs);xs=xs[o];zs=zs[o]
    x1=find_x1(xs,zs)
    res=find_jumps(xs,zs,x1,nk)
    ks=[];sizes=[]
    for k,s in res:
        if s is not None and s>0: ks.append(k);sizes.append(s)
    ks=np.array(ks);sizes=np.array(sizes)
    # fit sqrt(1/size) = a*(k+k0): sqrt(1/size) linear in k
    y=1.0/np.sqrt(sizes)
    A=np.vstack([ks,np.ones(len(ks))]).T
    a,ak0=np.linalg.lstsq(A,y,rcond=None)[0]  # y = a*k + a*k0
    k0=ak0/a
    # residual
    fit=a*ks+ak0; rms=np.sqrt(np.mean((y-fit)**2))/np.mean(y)
    return x1,a,k0,rms,len(sizes)

files=sorted(glob.glob('data/section-k*.npz'))
print('K-independence of discontinuity size law  size(k)~1/(a(k+k0))^2')
print('file                    K?    x1        slope a    shift k0    relrms  n')
for f in files:
    try:
        x1,a,k0,rms,n=analyze(f)
        K=int(''.join(c for c in os.path.basename(f) if c.isdigit()))
        print(f'{os.path.basename(f):22s} {K:5d} {x1:.6f}  {a:.4f}   {k0:8.3f}  {rms:.4f}  {n}')
    except Exception as e:
        print(f'{f}: ERROR {e}')
