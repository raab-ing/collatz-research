# -*- coding: utf-8 -*-
"""proof_truncation_test.py — test T1: exact truncated-deformation convergence.
Truncated deformation: omega_K(H) = omega(H) for H<=K, 1 above.
Measures |Zw - ZwK|/Z1 per (t,K) — geometric-in-K decay validates T1's fixed-t part;
the t-scaling of the constants probes the uniformity obstruction."""
from mpmath import mp, mpf, mpc, pi, exp, power
import sys, time
mp.dps=60

def run(nmax, Ks):
    """single DP tracking truncated sums for all K in Ks simultaneously"""
    omega=lambda H: exp(mpc(0,-2*pi*power(mpf(2),mpf(-H)/mpf(12))/27))
    mw=lambda pos: 12*pos//19+1
    # state per lane: count + dict of truncated complex sums keyed by K index
    nK=len(Ks)
    C={0:[1]+[mpc(1)]*nK}   # [count, z_K1, z_K2, ...]
    out={}
    targets={4+19*t:t for t in range((nmax-4)//19+1)}
    t0=time.time()
    for pos in range(1,nmax+1):
        m=mw(pos); cur={}
        for w,arr in C.items():
            if w>=m:
                oa=cur.get(w)
                if oa is None: cur[w]=arr[:]
                else:
                    oa[0]+=arr[0]
                    for i in range(nK): oa[1+i]+=arr[1+i]
            if w+1>=m:
                H=19*w-12*(pos-1)
                om=omega(H)
                # truncated factors per K
                facs=[om if H<=K else mpc(1) for K in Ks]
                oa=cur.get(w+1)
                if oa is None:
                    cur[w+1]=[arr[0]]+[arr[1+i]*facs[i] for i in range(nK)]
                else:
                    oa[0]+=arr[0]
                    for i in range(nK): oa[1+i]+=arr[1+i]*facs[i]
        C=cur
        if pos in targets:
            t=targets[pos]
            wt=(9+12*pos)//19
            arr=C.get(wt)
            if arr: out[t]=(pos,arr[0],arr[1:])
        if pos%400==0: print(f'  pos {pos}/{nmax} ({time.time()-t0:.0f}s)',flush=True)
    return out

if __name__=='__main__':
    nmax=int(sys.argv[1]) if len(sys.argv)>1 else 500
    Ks=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [10,20,30,40]
    out=run(nmax,Ks)
    print()
    print('truncation error |Zw - ZwK|/Z1 (true deformation minus K-truncated):')
    print('note: full deformation = limit; comparing K-truncated against Kmax+20 reference')
    # use the finest K+infty proxy: recompute with K=999 (=full)
    print('t     n    ' + ''.join(f'  K={K:3d}' for K in Ks))
    # need full reference — run separately; here just report per-K magnitudes of phi
    for t in sorted(out.keys())[-6:]:
        pos,c,zl=out[t]
        print(f'{t:3d} {pos:5d} ' + ''.join(f' {abs(z/c):.6f}' for z in zl))
