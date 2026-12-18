# -*- coding: utf-8 -*-
"""zoom_fp2.py — deep-zoom renormalization fixed-point test on the 4M scan.
For each CF scale q, extract the mean section profile in the window +-delta_q
around the phase discontinuity at x=0, in the NORMALIZED coordinate u=x/delta.
Fixed-point hypothesis: normalized profiles converge across scales.
Also measures amplitude-vs-scale to detect value rescaling."""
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
    print(f'{len(zv)} scatter pts (second half), lane 0')
    xc=((ph+0.5)%1.0)-0.5   # centered phase in [-0.5,0.5)
    scales=[]
    for p,q in [(31,84),(179,485),(926+ 0,1054)]:
        pass
    # use exact convergent/semiconvergent distances
    qs=[(31,84),(179,485),(547,1054)]
    # NOTE: 1054=2*485+84 semiconvergent: p=2*179+31=389? check: 1054*nu=389.02...
    for p,q in qs:
        r=round(q*nu)
        d=abs(q*nu-r)
        print(f'q={q}: q*nu={q*nu:.6f} round={r} delta={d:.4e}')
    print()
    NB=20  # bins per half-side in normalized u in [0,1]
    profs={}
    for p,q in qs:
        r=round(q*nu); delta=abs(q*nu-r)
        sel=np.abs(xc)<=delta
        u=xc[sel]/delta   # in [-1,1]
        v=zv[sel]
        # mean profile in normalized bins on right (u>0) and left (u<0)
        pr=np.full(NB,np.nan+0j); pl=np.full(NB,np.nan+0j)
        for i in range(NB):
            sr=(u>=i/NB)&(u<(i+1)/NB)
            sl=(u>=-(i+1)/NB)&(u<-i/NB)
            if sr.sum()>2: pr[i]=v[sr].mean()
            if sl.sum()>2: pl[i]=v[sl].mean()
        profs[q]=(pr,pl,v.mean())
        print(f'q={q}: delta={delta:.3e} pts={sel.sum()}  right Re: {np.nanmin(pr.real):.4f}..{np.nanmax(pr.real):.4f}  left Re: {np.nanmin(pl.real):.4f}..{np.nanmax(pl.real):.4f}')
    print()
    print('PROFILE SHAPE COMPARISON (normalized u-bins, right side real part):')
    for p,q in qs:
        pr,pl,m=profs[q]
        row=' '.join(f'{x:.4f}' for x in pr.real)
        print(f'  q={q}: {row}')
    print()
    print('left side real part (bins ordered outward from 0):')
    for p,q in qs:
        pr,pl,m=profs[q]
        row=' '.join(f'{x:.4f}' for x in pl.real)
        print(f'  q={q}: {row}')
    print()
    # amplitude scaling: jump size across the discontinuity vs scale
    print('AMPLITUDE vs SCALE: jump Re(z)(0+)-Re(z)(0-) at innermost bins:')
    for p,q in qs:
        pr,pl,m=profs[q]
        jmp=pr[0].real-pl[0].real
        print(f'  q={q}: jump={jmp:.5f}  delta={abs(q*nu-round(q*nu)):.3e}')
    # defect between successive normalized profiles
    print()
    print('DEFECT between scales (rms of profile difference, common finite bins):')
    keys=[q for _,q in qs]
    for a,b in zip(keys,keys[1:]):
        pra,pla,_=profs[a]; prb,plb,_=profs[b]
        fr=np.isfinite(pra.real)&np.isfinite(prb.real)
        fl=np.isfinite(pla.real)&np.isfinite(plb.real)
        dr=np.sqrt(np.mean((pra.real[fr]-prb.real[fr])**2)) if fr.sum() else np.nan
        dl=np.sqrt(np.mean((pla.real[fl]-plb.real[fl])**2)) if fl.sum() else np.nan
        print(f'  q={a} vs q={b}: right rms {dr:.5f} ({fr.sum()} bins)  left rms {dl:.5f} ({fl.sum()} bins)')

if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else 'data/cst-dense-irr-4M.npz')
