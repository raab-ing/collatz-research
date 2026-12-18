"""erg_devrate.py — measure convergence rate of mu_v to quasi-periodic orbit.

mu_v ~ M(phi_v) + (deviation).  Estimate M(phi) on fine phase grid using
LATE v only, then look at deviation mu_v - M(phi_v) in EARLY vs LATE windows
at matched phases -> decay rate of the transient.
"""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)

def load(m,s=3):
    mu=np.load(f"mu_sturm_{m}_{s}.npy"); g=np.load(f"gword_{m}_{s}.npy")
    return mu,g

def phasefit(mu, vv, NB=800):
    ph=(ALPHA*(vv-1))%1.0   # phase {alpha(v-1)} was better
    edges=np.linspace(0,1,NB+1); ind=np.digitize(ph,edges)-1
    M=np.full(NB,np.nan)
    for b in range(NB):
        mask=ind==b
        if mask.sum()>5: M[b]=mu[mask].mean()
    # interpolate nan
    good=np.isfinite(M)
    Mi=np.interp(np.arange(NB), np.where(good)[0], M[good])
    return Mi, edges, ind

def M_of(mu_fit_edges, Mi, ph):
    # ph in [0,1) -> bin index -> interpolated value (piecewise const approx via nearest)
    NB=len(Mi)
    idx=np.clip((ph*NB).astype(int),0,NB-1)
    return Mi[idx]

m=400000
mu,g=load(m,3)
vv=np.arange(1,m+1); muv=mu[1:m+1]
# fit M on TOP quarter only (most asymptotic)
sel=(vv>=3*m//4)
Mi,edges,ind=phasefit(muv[sel], vv[sel], NB=800)
ph_all=(ALPHA*(vv-1))%1.0
M_all=M_of(edges,Mi,ph_all)
dev=muv-M_all
# deviation stats in windows
print("windowed |dev| and dev^2 (mu - M(phase)):")
for a,b in [(m//8,m//4),(m//4,m//2),(m//2,3*m//4),(3*m//4,m)]:
    s2=(vv>=a)&(vv<b)
    d=dev[s2]
    print(f"  v[{a},{b}): mean|dev|={np.abs(d).mean():.5f} rms={np.sqrt((d**2).mean()):.5f} std={d.std():.5f} max|dev|={np.abs(d).max():.4f}")
# Does dev decay like 1/v? compute dev*v in windows (signed mean ~ C(phi)/v -> mean*C)
print("\nwindowed mean(dev)*v and mean(dev)*v^1.5:")
for a,b in [(m//8,m//4),(m//4,m//2),(m//2,3*m//4),(3*m//4,m)]:
    s2=(vv>=a)&(vv<b)
    d=dev[s2]; vc=vv[s2]
    print(f"  v[{a},{b}): mean(dev)*v={np.mean(d*vc):.4f}  mean(dev)*v^1.5={np.mean(d*vc**1.5):.4f}  mean(dev)*sqrt(v)={np.mean(d*np.sqrt(vc)):.4f}")
# correlation of dev with g_{v-1},g_{v-2} (local word)
gv=np.array([g[v-1] if v-1<len(g) else 0 for v in vv])
gprev=np.array([g[v-2] if v-2>=0 and v-2<len(g) else 0 for v in vv])
print("\ndev vs (g_{v-1},g_v... actually g[v-1]=g_v):")
for gvval in [0,1,2]:
    mask=gv==gvval
    if mask.sum(): print(f"  g_v={gvval}: mean dev={dev[mask].mean():.5f} std={dev[mask].std():.5f}")
# two-letter local context
g2=np.array([g[v-2] if v-2>=0 and v-2<len(g) else -1 for v in vv])
print("dev by (g_{v-1},g_v) pair (last 200k):")
sel2=vv>m//2
for a_ in [0,1,2]:
    row=[]
    for b_ in [0,1,2]:
        mask=(g2==a_)&(gv==b_)&sel2
        row.append(f"{dev[mask].mean():+.4f}" if mask.sum()>50 else "  -  ")
    print(f"  g_{{v-1}}={a_}: "+" ".join(row))
np.save("devrate_dev.npy", dev)
np.save("devrate_Mi.npy", Mi)
