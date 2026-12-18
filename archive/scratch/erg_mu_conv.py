"""erg_mu_conv.py — does mu_v converge to a function of phase {alpha v}?

Test: bin by phase, compute conditional mean/std of mu_v in dyadic v-windows.
If std -> 0 as v -> infty, mu_v -> M(phase).  Also fit M and look at residual.
"""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)

def analyze(m, s=3, nbins=40):
    mu = np.load(f"mu_sturm_{m}_{s}.npy")
    vv = np.arange(1, m+1)
    muv = mu[1:m+1]
    ph = (ALPHA*vv) % 1.0
    edges = np.linspace(0,1,nbins+1)
    inds = np.digitize(ph, edges)-1
    # dyadic windows in v: [m/2,m], [m/4,m/2], [m/8,m/4] ...
    print(f"=== m={m} ===")
    lo = m//64
    hi = m
    # windows: geometric
    bounds = []
    x = m
    while x > m//64:
        bounds.append((x//2, x))
        x //= 2
    bounds = bounds[::-1]
    for (a,b) in bounds:
        sel = (vv>=a)&(vv<b)
        if sel.sum()<100: continue
        phv = ph[sel]; muv2 = muv[sel]
        ind2 = np.digitize(phv, edges)-1
        # overall std within window after removing phase-conditional mean
        # compute residual: mu - binned mean (using this window's bins)
        resid = np.zeros_like(muv2)
        for bb in range(nbins):
            mask = ind2==bb
            if mask.sum()>3:
                resid[mask] = muv2[mask]-muv2[mask].mean()
            else:
                resid[mask] = muv2[mask]-muv2.mean()
        print(f"v in [{a},{b}): raw std={muv2.std():.4f}  resid-after-phase-mean std={resid.std():.5f}  mean={muv2.mean():.4f}")
    # finest: last window only, bin means
    a,b = bounds[-1]
    sel=(vv>=a)&(vv<b); phv=ph[sel]; muv2=muv[sel]; ind2=np.digitize(phv,edges)-1
    print("last-window phase-bin means (40 bins):")
    line=[]
    for bb in range(nbins):
        mask=ind2==bb
        line.append(f"{muv2[mask].mean():.3f}" if mask.sum()>0 else "  -  ")
    for i in range(0,nbins,10):
        print("  "+" ".join(line[i:i+10]))

if __name__=='__main__':
    analyze(100000,3)
    analyze(20000,3)
