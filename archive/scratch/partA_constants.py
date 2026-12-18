"""Part A constant certification: induction lemma inputs.

Checks:
- zeta(4/3), zeta(1+delta) values
- |a_k|*sqrt(k) max over k<=K (pk_data_300k.npz)  -> empirical A
- |e_j|*j^{4/3} max over j<=K (routeA_probe300k.npz) -> base-case M
- h0 value
- Berry-Esseen A = C_BE * beta_3, beta_3 = E|X|^3/sigma^3
- resulting N_0 from bootstrap condition
"""
import math, numpy as np

rho=1.0/math.log2(3.0)
sig2=rho*(1-rho); sig=math.sqrt(sig2)
# third absolute moment of centered increment X in {1-rho,-rho}
EX3=rho*(1-rho)**3+(1-rho)*rho**3
beta3=EX3/sig**3
print(f'rho={rho:.10f} sig2={sig2:.6f} sig={sig:.6f}')
print(f'E|X|^3={EX3:.6f}  beta3={beta3:.6f}')
for Cbe in [0.5121,0.52,0.56,0.78]:
    print(f'  C_BE={Cbe}: A={Cbe*beta3:.4f}')

# zeta values via direct sum (accelerated)
def zeta(s, N=2000000):
    # sum k^-s to N plus tail ~ N^{1-s}/(s-1)
    k=np.arange(1,N+1)
    return float(np.sum(k.astype(float)**(-s))) + N**(1-s)/(s-1)
for d in [1/3,0.30,0.28,0.25]:
    print(f'zeta(1+{d:.3f})={zeta(1+d):.4f}')

# pk data
d=np.load('scratch/pk_data_300k.npz'); p=d['p']; K=len(p)-1
a=p-0.5
ak=np.abs(a[1:])*np.sqrt(np.arange(1,K+1))
imax=int(np.argmax(ak))
print(f'\nmax |a_k|sqrt(k) over k<=300000: {ak[imax]:.4f} at k={imax+1}')
for lo in [10,100,1000,10000,100000,299999]:
    print(f'   k={lo}: |a_k|sqrt(k)={abs(a[lo])*math.sqrt(lo):.4f}')
# also max |a_k|sqrt(k) restricted k>=k0 (tail behavior)
for k0 in [100,1000,10000]:
    seg=ak[k0-1:]
    print(f'   max over k>={k0}: {seg.max():.4f}')

# e_j data
e=np.load('scratch/routeA_probe300k.npz')['e']
K2=len(e)-1
jj=np.arange(1,K2+1)
for delta,Mtest in [(1/3,0.3),(1/3,1.0),(0.30,1.0)]:
    vals=np.abs(e[1:])*jj**(1.0+delta)
    print(f'max |e_j| j^(1+delta) delta={delta}: {vals.max():.4f} at j={int(np.argmax(vals))+1}')
# check |e_j|<=0.3 j^{-4/3} violations
viol=np.sum(np.abs(e[1:])>0.3*jj**(-4.0/3.0))
print(f'violations of |e_j|<=0.3 j^(-4/3): {viol}')
# h0
h=np.zeros(K+1); h[1:]=a[1:]/np.arange(1,K+1)
h0=float(np.sum(h[1:]))
print(f'h0 (K={K}) = {h0:.6f};  e^h0/sqrt(pi)={math.exp(h0)/math.sqrt(math.pi):.6f}')

# Bootstrap N_0: need [A/M + 2 A zeta(1+d)] n^{d-1/2} + A 2^{3/2+d} n^{-1/2} <= 1
# solve numerically for given A,M,delta
def N0(A,M,delta):
    z=zeta(1+delta)
    # f(n)= (A/M + 2*A*z)*n^{delta-0.5} + A*2**(1.5+delta)*n**(-0.5) - 1 <=0
    lo,hi=1.0,1e12
    def f(n):
        return (A/M+2*A*z)*n**(delta-0.5)+A*2**(1.5+delta)*n**(-0.5)-1.0
    if f(1)>0 and f(1e12)>0: return None
    for _ in range(200):
        mid=math.sqrt(lo*hi)
        if f(mid)<=0: hi=mid
        else: lo=mid
    return hi
for A in [0.45,0.568,0.6,0.8,1.0,1.34]:
    for d in [1/3,0.30]:
        print(f'A={A} delta={d:.3f}: N0={N0(A,1.0,d):.3e}')
