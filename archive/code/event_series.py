# -*- coding: utf-8 -*-
"""event_series.py — extract the advance-event series: the dynamically meaningful object.
Lanes freeze between boundary advances, so all structure lives in the event sequence:
event index m -> (position n_m, phase x_m, z-value after advance)."""
import numpy as np, sys

def extract(path,alpha,out=None):
    d=np.load(path)
    z=d['cr'][:,0]+1j*d['ci'][:,0]
    mw=d['mw']
    adv=np.diff(mw)>0  # adv[n] True means boundary advanced from n to n+1
    ev=np.nonzero(adv)[0]+1  # positions n+1 where new mw first appears hmm — check semantics
    # z values just after advance: at position n+1 lane0 corresponds to new mw
    n0=int(len(z)*0.5)
    sel=ev>=n0
    evn=ev[sel]
    ns=evn.astype(np.int64)
    ph=(ns/alpha)%1.0
    zv=z[evn]
    print(f'{path}: {len(evn)} events in second half, density {len(evn)/(len(z)-n0):.5f} vs 1/alpha={1/alpha:.5f}')
    if out:
        np.savez(out,m=np.arange(len(evn)),n=ns,ph=ph,z=zv)
        print(f'saved -> {out}')
    return evn,ph,zv

if __name__=='__main__':
    alpha=np.log2(3.0)
    extract(sys.argv[1] if len(sys.argv)>1 else 'data/cst-dense-irr-4M.npz',
            alpha, sys.argv[2] if len(sys.argv)>2 else 'data/events-irr-4M.npz')
