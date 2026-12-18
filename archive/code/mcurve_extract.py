# -*- coding: utf-8 -*-
"""mcurve_extract.py — reproducible extraction of boundary-lane modulation curves.
The invariant section M(x): boundary-lane complex average z(n, mw(n)) organized
by rotation phase phi(n) = (n/alpha) mod 1.
- irrational scan: alpha = log2(3)
- rational scan P/Q: alpha = P/Q, phase cycles exactly through Q values -> staircase
Usage: python mcurve_extract.py <scan.npz> <alpha_mode> <nbins> <n0> <n1> <out.npz>
alpha_mode: 'irr' or 'rat' (uses exact P/Q from filename metadata args)"""
import numpy as np, sys

def extract(scanfile, alpha, nbins, n0, n1, outfile):
    d=np.load(scanfile)
    cr,ci=d['cr'],d['ci']
    z=cr[:,0]+1j*ci[:,0]          # boundary lane complex average
    n1=min(n1,len(z)-1)
    ns=np.arange(n0,n1+1)
    phase=(ns/alpha)%1.0
    zv=z[n0:n1+1]
    # bin means
    idx=np.floor(phase*nbins).astype(int)%nbins
    cnt=np.bincount(idx,minlength=nbins)
    sr=np.bincount(idx,weights=zv.real,minlength=nbins)
    si=np.bincount(idx,weights=zv.imag,minlength=nbins)
    with np.errstate(invalid='ignore',divide='ignore'):
        M=sr/np.maximum(cnt,1)+1j*si/np.maximum(cnt,1)
    M[cnt==0]=np.nan
    np.savez(outfile,M=M,nb=nbins,cnt=cnt,alpha=alpha,n0=n0,n1=n1)
    print(f'{outfile}: bins={nbins}, filled={np.sum(cnt>0)}, min/max count per bin {cnt[cnt>0].min()}/{cnt.max()}')
    return M,cnt

if __name__=='__main__':
    scan=sys.argv[1]
    if sys.argv[2]=='irr':
        alpha=np.log2(3.0)
    else:
        alpha=float(sys.argv[2])  # pass rational alpha directly as decimal
    nbins,n0,n1=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
    extract(scan,alpha,nbins,n0,n1,sys.argv[6])
