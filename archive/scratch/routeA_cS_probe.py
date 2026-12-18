"""routeA_cS_probe.py — extract c_S, the O(1/k) Stirling coefficient in
sqrt(k)*kappa(k,i) = Phi_i(frac(k rho)) * (1 + c_S/k + O(1/k^2)).

If c_S is small (~1), then c_W=1/2+c_S~1.5 and M_r~2*Q_max*(1+c_W)~30-45 —
inside the certificate budget.  If c_S~10+, M_r too loose.

Method: kappa(k,0)=C(k,floor(k rho)+1) mu^-k is explicit.  Fit
Phi_0(theta)=A0*r^(1-theta) (log-linear, like the summed Phi), then
residual e(k)=sqrt(k)kappa(k,0)/Phi_0(frac(k rho))-1 ~ c_S/k.
Report k*e(k) -> c_S estimate, and its k-dependence.
"""
import math, numpy as np
rho=math.log(2)/math.log(3); r=(1-rho)/rho
H2=-(rho*math.log2(rho)+(1-rho)*math.log2(1-rho)); mu=2.0**H2; lnmu=math.log(mu)
def logC(k,b): return math.lgamma(k+1)-math.lgamma(b+1)-math.lgamma(k-b+1)
def kappa0(k):
    b=int(math.floor(k*rho))+1
    return math.exp(logC(k,b)-k*lnmu) if b<=k else 0.0

# scan k, compute sqrt(k)kappa(k,0)/r^(1-frac(k rho)) -> should -> A0 const
KMAX=120000
ks=np.arange(2000,KMAX+1)
fr=np.array([(k*rho)%1.0 for k in ks])
# compute in chunks (lgamma per k)
vals=np.zeros(len(ks))
for idx,k in enumerate(ks):
    vals[idx]=math.sqrt(k)*kappa0(int(k))/ (r**(1.0-fr[idx]))
A0=np.median(vals[-20000:])
print('A0 (median sqrt(k)k0/r^(1-th), k>100k):',round(A0,4))
print('A0 spread last 20k: [%.4f,%.4f]'%(vals[-20000:].min(),vals[-20000:].max()))
# residual c_S: e(k)=sqrt(k)k0/(A0 r^(1-th))-1 ~ c_S/k ; k*e(k)->c_S
res=vals/A0-1.0
ke=ks*res
# bin by k to see convergence of k*e(k)
for lo,hi in [(2000,5000),(5000,10000),(10000,20000),(20000,40000),(40000,80000),(80000,120000)]:
    m=(ks>=lo)&(ks<hi)
    if m.sum():
        print('k[%d,%d): k*e(k) med=%.3f mean=%.3f  (=> c_S~%.2f)'%(lo,hi,np.median(ke[m]),ke[m].mean(),np.median(ke[m])))
# also check e(k) sign pattern / quasi-periodic residual
print('sample k*e(k) at k=50000..50020:',np.round(ke[(ks>=50000)&(ks<50021)],3))
