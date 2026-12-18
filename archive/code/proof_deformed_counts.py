# -*- coding: utf-8 -*-
"""proof_deformed_counts.py — exact high-precision deformed counts Z_omega(t).
SINGLE forward DP to max length, reading off counts at lengths n=4+19t as passed.
Cost O(n^2) lane-updates total, not O(sum n_t^2)."""
from mpmath import mp, mpf, mpc, pi, exp, power
import pickle, sys, time

mp.dps=80

def counts(tmax):
    nmax=4+19*tmax
    targets={4+19*t:t for t in range(tmax+1)}
    omega=lambda H: exp(mpc(0,-2*pi*power(mpf(2),mpf(-H)/mpf(12))/27))
    mw=lambda pos: 12*pos//19+1
    out={}
    C={0:(1,mpc(1))}
    t0=time.time()
    for pos in range(1,nmax+1):
        m=mw(pos); cur={}
        for w,(c,zv) in C.items():
            if w>=m:
                oc,oz=cur.get(w,(0,mpc(0)))
                cur[w]=(oc+c,oz+zv)
            if w+1>=m:
                H=19*w-12*(pos-1)
                om=omega(H)
                oc,oz=cur.get(w+1,(0,mpc(0)))
                cur[w+1]=(oc+c,oz+zv*om)
        C=cur
        if pos in targets:
            t=targets[pos]
            wt=(9+12*pos)//19
            c,zv=C.get(wt,(0,mpc(0)))
            out[t]=(pos,c,zv)
        if pos%200==0:
            print(f'  pos {pos}/{nmax} lanes {len(C)} elapsed {time.time()-t0:.0f}s',flush=True)
    return out

if __name__=='__main__':
    tmax=int(sys.argv[1]) if len(sys.argv)>1 else 90
    out=counts(tmax)
    pickle.dump(out,open('data/deformed-counts-19-12.pkl','wb'))
    print(f'saved data/deformed-counts-19-12.pkl through t={tmax}')
    print()
    print('t    n     |Phi|')
    for t in [5,10,20,40,60,80,90]:
        if t in out:
            n,c,zv=out[t]
            if c: print(f'{t:3d} {n:5d}  {float(abs(zv/c)):.8f}')
