"""Cross-checks for the memo:

A) G(x) ~ C * V(x) * u_c^{-x}   (renewal function x exponential tilt)
   using V_renewal_grid.npy and pinned.npz profile.

B) tailwc(n) = sum_{b>n rho} C(n,b) ~ c * mu^n * n^{-1/2}; extract c,
   then predict B_L amplitude = exp(c*zeta(3/2)) * c  (Puiseux exp analysis)
   and compare with observed Bnorm mean ~10.6.
"""
import numpy as np, math
from math import comb, log, exp, sqrt, pi


rho=math.log(2)/math.log(3); alpha=math.log2(3.0)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho); mu=2.0**H2
u_c=rho/(1-rho)
print(f'mu={mu:.10f} u_c={u_c:.10f} ln u_c={math.log(u_c):.10f}')

# ---------- A) profile check ----------
d=np.load('scratch/gf_route/pinned.npz')
t,x,y,Bnorm=d['t'],d['x'],d['y'],d['Bnorm']
big=t>0.7*int(d['MAXL'])
Vg=np.load('scratch/V_renewal_grid.npy'); Vx=Vg[0]; Vv=Vg[1]
def Vof(x): return float(np.interp(x,Vx,Vv,left=Vv[0],right=Vv[-1]))
# build mean profile in x bins (fine, x in [0.2,12])
xb=x[big]; yb=y[big]
bins=np.arange(0.0,12.5,0.5)
print('\nx_bin   meanG    V(x)     u_c^-x    pred=C*V*u_c^-x  ratio G/pred')
# first estimate C from x~2 region
for i in range(len(bins)-1):
    m=(xb>=bins[i])&(xb<bins[i+1])
    if m.sum()<20: continue
    xc=(bins[i]+bins[i+1])/2
    G=yb[m].mean()
    Vxv=Vof(xc); tilt=u_c**(-xc)
    pred=Vxv*tilt
    print(f'{xc:5.2f} {G:8.4f} {Vxv:8.3f} {tilt:9.5f} {pred:10.4f}   {G/pred:8.4f}')
# fit C on x in [1,8]
msk=(xb>=1)&(xb<=8)
Cvals=yb[msk]/np.array([Vof(xx)*u_c**(-xx) for xx in xb[msk]])
print(f'\nC=G/(V u_c^-x): mean={Cvals.mean():.4f} std={Cvals.std():.4f} median={np.median(Cvals):.4f}')
print('(expect C ~ c_fluct/sqrt(2 pi rho(1-rho)) ~ 1.0026/1.2097 ~ 0.829)')

# ---------- B) tailwc asymptotic ----------
def minw(t): return int(math.floor(t*rho))+1
def tailwc(n):
    lo=minw(n)
    return sum(comb(n,b) for b in range(lo,n+1))
ns=np.arange(200,501,25)
tw=np.array([tailwc(int(n)) for n in ns],dtype=float)
# fit log(tw) = n lnmu -0.5 ln n + ln c + a/n  (mu known)
yy=np.log(tw)-ns*math.log(mu)+0.5*np.log(ns)
A=np.vstack([np.ones_like(ns),1.0/ns]).T
coef,*_=np.linalg.lstsq(A,yy,rcond=None)
print(f'\ntailwc fit: ln c={coef[0]:.4f} -> c={exp(coef[0]):.4f}, 1/n coef={coef[1]:.3f}')
res=yy-A@coef
print(f'  resid std={res.std():.4f} max={np.abs(res).max():.4f}')
# show sawtooth: print tw*n^0.5/mu^n for consecutive n near end
print('\nn, tw*n^.5/mu^n:')
for n in range(480,501):
    v=tailwc(n)*math.sqrt(n)/mu**n
    print(f'  {n}: {v:.4f}  frac(n rho)={ (n*rho)%1:.4f}')
