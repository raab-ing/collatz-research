# -*- coding: utf-8 -*-
"""stair_exact.py — exact staircase extraction and cross-scale comparison.
Rational slope P/Q scan: phase(n) = nQ/P mod 1 hits exactly P distinct values j/P.
Mean z per phase-index j = exact staircase (noise-free apart from cycle averaging).
Then: order phases on circle, compute exact jump spectrum, compare across scales."""
import numpy as np, sys

def load_stair(path,P,Q,frac0=0.5):
    d=np.load(path)
    z=d['cr'][:,0]+1j*d['ci'][:,0]
    mw=d['mw']
    n0=int(len(z)*frac0)
    ns=np.arange(n0,len(z),dtype=np.int64)
    # exact integer phase: (n*Q) mod P  — careful: n can be huge, use int64 modular arithmetic
    j=(ns*Q)%P
    zv=z[n0:]
    # mean z per j
    M=np.full(P,np.nan+0j)
    cnt=np.bincount(j,minlength=P)
    sr=np.bincount(j,weights=zv.real,minlength=P)
    si=np.bincount(j,weights=zv.imag,minlength=P)
    M=sr/np.maximum(cnt,1)+1j*si/np.maximum(cnt,1)
    return M,cnt

def jumps(M,P,Q):
    # rotation nu' = 1-Q/P; orbit point for index k: (-k*nu') mod 1 = (k*(Q-P?)) hmm
    # phases are j/P; adjacent-on-circle ordering -> jump sizes
    order=np.argsort(np.arange(P)/P)  # trivial — phases ARE j/P in order
    vals=M  # M[j] is value at phase j/P
    # jump at phase boundary between j/P and (j+1)/P
    jmp=np.zeros(P,dtype=complex)
    for j in range(P):
        jmp[j]=vals[(j+1)%P]-vals[j]
    mag=np.abs(jmp)
    return mag,jmp

def main():
    for path,P,Q in [('data/cst-dense-rat485-306-400k.npz',485,306),
                     ('data/cst-dense-rat1054-665-1M.npz',1054,665)]:
        M,cnt=load_stair(path,P,Q)
        print(f'{path}: P={P} phases, min/mean/max pts per phase {cnt.min()}/{cnt.mean():.0f}/{cnt.max()}')
        mag,jmp=jumps(M,P,Q)
        # biggest jumps — positions and sizes
        idx=np.argsort(mag)[::-1][:12]
        print('  top jumps: pos(j/P), size:')
        for i in idx:
            print(f'    j/P={i}/{P}={i/P:.5f}  |jump|={mag[i]:.5f}  jump={jmp[i]:.4f}')
        # how many jumps are nonzero (above tiny threshold)?
        thr=mag.max()*1e-3
        nz=(mag>thr).sum()
        print(f'  jumps above 1e-3 of max: {nz} of {P}')
        # distribution: sorted magnitudes — power law test
        srt=np.sort(mag)[::-1]
        rnk=np.arange(1,P+1)
        gd=srt>thr
        if gd.sum()>5:
            la=np.log(rnk[gd]); lb=np.log(srt[gd])
            A=np.column_stack([np.ones_like(la),la])
            c,_,_,_=np.linalg.lstsq(A,lb,rcond=None)
            print(f'  rank-size power law: size ~ rank^{c[1]:.3f}  ({gd.sum()} jumps)')
        print()

if __name__=='__main__':
    main()
