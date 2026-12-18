"""erg_periodic2.py — periodic-env mu_v transient rate + logC asymptotic.
For periodic g, mu_v -> period-p orbit; measure approach rate and logC exponent.
"""
import math
import numpy as np
from erg_mu import dp_mu

m=80000
# g=(2,1) alternating
g=np.tile([2,1],m//2)[:m-1].astype(np.int64)
H=int(4.0*math.sqrt(m*math.log(m))+150)
logC,mu,f=dp_mu(m,g,H)
vv=np.arange(1,m+1); muv=mu[1:m+1]
# periodic mean P_i = mean of mu over residue class in last period
# residue of v mod 2
for res in [0,1]:
    mask=(vv%2)==res
    P=muv[mask & (vv>m//2)].mean()
    print(f"residue {res}: P={P:.6f}")
# transient: dev = mu_v - P_{v mod 2}; fit dev ~ c/v on second half
P0=muv[((vv%2)==0)&(vv>m//2)].mean(); P1=muv[((vv%2)==1)&(vv>m//2)].mean()
Pv=np.where(vv%2==0,P0,P1)
dev=muv-Pv
sel=vv>m//2
x=vv[sel].astype(float); y=dev[sel]
print(f"dev stats 2nd half: mean={y.mean():.5f} std={y.std():.5f} max|dev|={np.abs(y).max():.5f}")
# fit dev*v
print(f"dev*v mean={np.mean(y*x):.4f} dev*v^1.5 mean={np.mean(y*x**1.5):.4f} dev*sqrt(v)={np.mean(y*np.sqrt(x)):.4f}")
# per-residue dev*v
for res in [0,1]:
    s2=sel&(vv%2==res)
    print(f"  res{res}: dev*v={np.mean(dev[s2]*vv[s2]):.4f} dev mean={dev[s2].mean():.5f}")
# logC asymptotic: need logC at several m -> rerun smaller m's cheaply? use this logC only
# fit using dp at multiple m
print("\nlogC vs m (g=(2,1)):")
for mm in [20000,40000,80000]:
    gg=np.tile([2,1],mm//2)[:mm-1].astype(np.int64)
    HH=int(4.0*math.sqrt(mm*math.log(mm))+150)
    lc,_,_=dp_mu(mm,gg,HH)
    print(f"  m={mm}: logC={lc:.4f}  logC/m={lc/mm:.5f}")
