# -*- coding: utf-8 -*-
"""zoom_fixedpoint.py — deep-zoom renormalization fixed-point test.
Uses exact scatter phase-value pairs (no binning) from the 4M deep scan.
Tests whether zoomed profiles of the M-section near x=0 at successive CF scales
converge to a fixed shape — the experimental heart of the renormalization program."""
import numpy as np, sys

def load_scatter(path,n0frac=0.5):
    d=np.load(path)
    cr,ci=d['cr'],d['ci']
    z=cr[:,0]+1j*ci[:,0]
    alpha=np.log2(3.0)
    n0=int(len(z)*n0frac); n1=len(z)-1
    ns=np.arange(n0,n1+1)[:len(z)-n0]
    ph=(ns/alpha)%1.0
    zv=z[n0:n0+len(ns)]
    return ns,ph,zv

def cf_scales(nu,jmax=6):
    # CF convergent denominators and closest-return distances for nu
    qs=[]
    # CF expansion of nu
    a=[]; x=nu
    for _ in range(12):
        a.append(int(np.floor(1/x)) if x>0 else 0)
        x=1/x-int(np.floor(1/x))
        if x<1e-12: break
    # convergents
    p0,p1,q0,q1=0,1,1,a[0] if a else 1
    # simpler: use known convergent denominators of nu from measurements
    return None

def zoomdata(ph,zv,delta):
    xc=((ph+0.5)%1.0)-0.5
    sel=np.abs(xc)<=delta
    return xc[sel],zv[sel]

def profile(xc,vv,delta,nbins=24):
    edges=np.linspace(-delta,delta,nbins+1)
    out=[]
    for i in range(nbins):
        s=(xc>=edges[i])&(xc<edges[i+1])
        if s.sum()>0:
            out.append((vv[s].mean(),s.sum()))
        else:
            out.append((np.nan+0j,0))
    return out

def main(path):
    nu=1-1/np.log2(3.0)
    ns,ph,zv=load_scatter(path)
    print(f'loaded {len(zv)} scatter points from {path}')
    print(f'nu = {nu:.10f}')
    # CF closest-return distances — from measured convergents of nu
    # convergent denominators of nu: compute
    def cf_dist(q): return abs(q*nu-round(q*nu))
    dens=[3,8,19,65,84,305,485,1054]
    print('denominator scan — best approximations:')
    best=[]
    bd=1
    for q in range(1,1100):
        dd=cf_dist(q)
        if dd<bd:
            bd=dd; best.append((q,dd))
    print('record closest returns:',[(q,f'{d:.2e}') for q,d in best])
    # zoomed profiles at successive scales
    print()
    print('ZOOM PROFILES at CF scales (right side x>0, normalized x/delta):')
    scales=[(q,d) for q,d in best if d*len(zv)>300]  # need enough scatter points
    print('usable scales (q,delta,points in window):')
    profs=[]
    for q,d in scales:
        xc,vv=zoomdata(ph,zv,d)
        npts=len(vv)
        print(f'  q={q}: delta={d:.4e} points={npts}')
        if npts>500:
            profs.append((q,d,xc,vv))
    # compare profiles at successive scales
    print()
    print('profile comparison — real part deviation from value at x=0+ :')
    for q,d,xc,vv in profs:
        pr=profile(xc,vv,d)
        row=[]
        for i,(m,c) in enumerate(pr):
            xn=(i+0.5)/len(pr)*2-1
            row.append((xn,m))
        zr=[m.real for xn,m in row if xn>0 and c>0]
        print(f'  q={q}: right-side real range {min(zr):.5f}..{max(zr):.5f}' if zr else f'  q={q}: no data')

if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else 'data/cst-dense-irr-4M.npz')
