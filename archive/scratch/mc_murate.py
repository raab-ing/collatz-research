"""mc_murate.py — vectorized precise rate of mu_v -> M(phi_v)."""
import numpy as np, math

ALPHA = math.log(3.0)/math.log(2.0)
mu = np.load("mu_sturm_400000_3.npy")
N = len(mu)
print("N =", N, "mu[:6] =", mu[:6])
v = np.arange(N)
NB = 800

def section_bin(phi, vals, mask, NB):
    bidx = np.minimum((phi[mask]*NB).astype(int), NB-1)
    Mbin = np.bincount(bidx, weights=vals[mask], minlength=NB)
    cnt = np.bincount(bidx, minlength=NB)
    good = cnt>0
    Mb = np.zeros(NB)
    Mb[good]=Mbin[good]/cnt[good]
    # fill empty by nearest good
    idx=np.where(good)[0]
    for b in range(NB):
        if not good[b]:
            d=np.abs(idx-b); Mb[b]=Mb[idx[d.argmin()]]
    return Mb, good

for name, phif in [("A:alpha(v-1)", lambda v:(ALPHA*(v-1.0))%1.0),
                   ("B:alpha v", lambda v:(ALPHA*v)%1.0)]:
    phi = phif(v)
    late = v >= N*0.5
    Mb, good = section_bin(phi, mu, late, NB)
    bidx_all = np.minimum((phi*NB).astype(int),NB-1)
    delta = mu - Mb[bidx_all]
    print(f"--- {name} ---")
    print("  M range", Mb[good].min(), Mb[good].max(), "mean", Mb[good].mean())
    meds=[];vc=[]
    for lo in range(20000, N-20000, 20000):
        s=(v>=lo)&(v<lo+20000)&(v>=1000)
        if s.sum()>0:
            med=np.median(np.abs(delta[s])); meds.append(med); vc.append(lo+10000)
            print(f"   v~{lo+10000}: med|delta|={med:.3e}  v*med={med*(lo+10000):.3f}")
    meds=np.array(meds);vc=np.array(vc)
    if len(meds)>3:
        A=np.polyfit(np.log(vc),np.log(meds),1)
        print(f"   log-log slope = {A[0]:.3f}")
    vd = v*delta
    sel = v>=200000
    Cbin = np.bincount(np.minimum((phi[sel]*NB).astype(int),NB-1), weights=vd[sel], minlength=NB)
    cnt2 = np.bincount(np.minimum((phi[sel]*NB).astype(int),NB-1), minlength=NB)
    Cb=np.zeros(NB); g2=cnt2>0; Cb[g2]=Cbin[g2]/cnt2[g2]
    idx=np.where(g2)[0]
    for b in range(NB):
        if not g2[b]:
            d=np.abs(idx-b); Cb[b]=Cb[idx[d.argmin()]]
    print(f"   v*delta range(late)=[{vd[sel].min():.3f},{vd[sel].max():.3f}]  C(phi) range [{Cb.min():.3f},{Cb.max():.3f}]")
    sel1=(v>=200000)&(v<300000); sel2=(v>=300000)
    print(f"   med v*delta [200k,300k)={np.median(vd[sel1]):.3f}  [300k,400k)={np.median(vd[sel2]):.3f}")
