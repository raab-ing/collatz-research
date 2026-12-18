"""erg_sturmdrift.py — for the STURMIAN word, extract mu_v = M(phi)+C(phi)/v per phase bin,
then compute orbit-mean of C(phi)/h(phi) and check = -3/2 (the -3/2 mechanism).
"""
import math
import numpy as np
from erg_mu import compute_g_word, dp_mu, ALPHA

m=60000
L=int(round(m*ALPHA-0.83))
g=compute_g_word(m,L)
H=int(4.0*math.sqrt(m*math.log(m))+150)
lc,mu,f=dp_mu(m,g,H)
# step v uses g[v-1], mu[v]; phi_v = {alpha*(v-1)}
v=np.arange(1,m)          # v=1..m-1
phi=(ALPHA*(v-1))%1.0
gv=g[v-1].astype(float)
muv=mu[v]
# restrict to v >= V0 for asymptotic regime
V0=m//3
sel=v>=V0
vv=v[sel]; ph=phi[sel]; gv=gv[sel]; y=muv[sel]
# phase bins
NB=60
edges=np.linspace(0,1,NB+1); bi=np.digitize(ph,edges)-1
# joint fit per bin: y = M + C/v  (also allow C2/v^2? keep simple)
M=np.full(NB,np.nan); C=np.full(NB,np.nan)
for b in range(NB):
    mask=bi==b
    if mask.sum()<200: continue
    x=vv[mask]; yy=y[mask]
    A=np.vstack([np.ones_like(x),1.0/x]).T
    cf,_,_,_=np.linalg.lstsq(A,yy,rcond=None)
    M[b],C[b]=cf
# h(phi)=g(phi)+M(phi): need g per phase -> use letter function g=1 if phi<0.415 else 2? 
# Actually g_v is determined by the word; per phase bin take mean g in bin.
gbar=np.full(NB,np.nan)
for b in range(NB):
    mask=bi==b
    if mask.sum()>0: gbar[b]=gv[mask].mean()
# orbit-mean of C/h over bins weighted by count (equidistribution -> uniform in phi)
h=M+gbar
w=C/h
valid=~np.isnan(w)
# weight each bin by its phase-width occupancy (uniform) -> simple mean over valid bins
print(f"valid bins {valid.sum()}/{NB}")
print(f"orbit-mean C/h = {np.nanmean(w):.4f}   [target -1.5]")
# also weight by bin counts
cnt=np.array([ (bi==b).sum() for b in range(NB)],float)
wmean=np.nansum(w*cnt)/np.nansum(cnt[valid] if False else cnt)
print(f"count-weighted C/h = {wmean:.4f}")
# distribution of C/h
print("C/h per bin:",np.round(w[valid],3))
# also directly: predicted log-coef = mean over v of C(phi_v)/(v*h) summed -> use integral approx
# sum_v C(phi_v)/(v h(phi_v)) ~ (mean_phi C/h)*log(m) only if C/h const; do proper: 
# coefficient = lim (1/log m) sum_v w(phi_v)/v ; compute partial
wphi=np.full(len(vv),np.nan)
for b in range(NB):
    mask=bi==b; wphi[mask]=w[b]
# sum over v of wphi/v for v in [V0,m): approximates integral * log(m/V0)... 
# Better: coefficient = (1/log m) * sum_{v=V0}^{m-1} wphi_v / v
S=np.nansum(wphi[~np.isnan(wphi)]/vv[~np.isnan(wphi)])
print(f"(1/log m)*sum w/v from V0..m = {S/math.log(m):.4f}  [vs -1.5; note sum starts at V0]")
# and the FULL drift sum including v<V0 transient contributes O(1), ignore
