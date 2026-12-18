# -*- coding: utf-8 -*-
"""mcurve_extract_rat.py — exact rational-phase extraction of the staircase modulation.
For slope alpha = P/Q rational: phase(n) = (n*Q mod P)/P computed in EXACT integer
arithmetic. The staircase is the exact object: P distinct phase classes."""
import numpy as np, sys

def extract_rat(scanfile, P, Q, nbins, n0, n1, outfile):
    d=np.load(scanfile)
    cr,ci=d['cr'],d['ci']
    z=cr[:,0]+1j*ci[:,0]
    n1=min(n1,len(z)-1)
    ns=np.arange(n0,n1+1,dtype=np.int64)
    # exact rational phase: (n*Q mod P)/P in integer arithmetic
    rem=(ns*Q)%P
    phase=rem.astype(np.float64)/P
    zv=z[n0:n1+1]
    idx=np.floor(phase*nbins).astype(int)%nbins
    cnt=np.bincount(idx,minlength=nbins)
    sr=np.bincount(idx,weights=zv.real,minlength=nbins)
    si=np.bincount(idx,weights=zv.imag,minlength=nbins)
    M=sr/np.maximum(cnt,1)+1j*si/np.maximum(cnt,1)
    M[cnt==0]=np.nan
    # also store exact per-class values keyed by remainder class
    cls=np.bincount(rem,minlength=P)
    clsr=np.bincount(rem,weights=zv.real,minlength=P)
    clsi=np.bincount(rem,weights=zv.imag,minlength=P)
    stair=clsr/np.maximum(cls,1)+1j*clsi/np.maximum(cls,1)
    np.savez(outfile,M=M,nb=nbins,cnt=cnt,P=P,Q=Q,n0=n0,n1=n1,stair=stair,rem_class_counts=cls)
    print(f'{outfile}: P={P} classes all filled={np.all(cls>0)}, bin fill={np.sum(cnt>0)}/{nbins}')

if __name__=='__main__':
    extract_rat(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7])
