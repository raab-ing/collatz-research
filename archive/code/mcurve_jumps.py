# -*- coding: utf-8 -*-
"""mcurve_jumps.py — controlled jump analysis of the boundary modulation curve.
Extracts significant jumps, tests locking against orbit families with randomrotation controls."""
import numpy as np

def load(f):
    d=np.load(f)
    return d['M'], int(d['nb'])

def jumps(M, nb, thresh_sigma=6):
    dMc=np.abs(np.roll(M,-1)-M)
    good=~np.isnan(dMc)
    med=np.median(dMc[good])
    thr=med*thresh_sigma  # median-based threshold
    idx=np.where(dMc>thr)[0]
    return [(j,(j+0.5)/nb,dMc[j]) for j in idx], dMc, med

def orbit_test(jump_phases, nu, kmax, control=True):
    """test whether jump phases concentrate near orbit points {k*nu} k<kmax.
    Returns mean distance in units of expected random distance, with controls."""
    orbit=np.array([(k*nu)%1 for k in range(kmax)])
    def meandist(phases, orb):
        ds=[]
        for p in phases:
            d=np.min(np.abs((orb-p+0.5)%1-0.5))
            ds.append(d)
        return np.mean(ds)
    obs=meandist(jump_phases, orbit)
    # control: random rotations
    rng=np.random.default_rng(7)
    ctr=[]
    for _ in range(200):
        nur=rng.random()
        orbc=np.array([(k*nur)%1 for k in range(kmax)])
        ctr.append(meandist(jump_phases,orbc))
    return obs, np.mean(ctr), np.std(ctr)

if __name__=='__main__':
    M,nb=load('data/Mc-irr-4320.npz')
    nu=1-1/np.log2(3.0)
    js,dMc,med=jumps(M,nb)
    print(f'{len(js)} significant jumps (>6x median {med:.2e}) out of {nb} bins')
    phases=np.array([j[1] for j in js])
    sizes=np.array([j[2] for j in js])
    for kmax in [20,50,100]:
        obs,cm,cs=orbit_test(phases,nu,kmax)
        z=(obs-cm)/cs if cs>0 else 0
        print(f'orbit k<{kmax}: jump-orbit distance {obs*nb:.2f} bins vs control {cm*nb:.2f}+-{cs*nb:.2f}  (z={z:+.1f})')
        obs2,cm2,cs2=orbit_test(phases,-nu%1,kmax)
        z2=(obs2-cm2)/cs2 if cs2>0 else 0
        print(f'reflected orbit: {obs2*nb:.2f} bins vs control {cm2*nb:.2f}  (z={z2:+.1f})')
    print()
    print('jump sizes vs phase (sorted by size):')
    order=np.argsort(sizes)[::-1]
    for i in order[:14]:
        print(f'  phase {phases[i]:.5f}  size {sizes[i]:.5f}')
