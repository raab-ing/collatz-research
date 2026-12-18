"""Route-A probe 1e: is psi_n = O(n^{-1}) or ~kappa n^{-1/2}? Check rigorous bound pieces."""
import math, numpy as np

d=np.load('scratch/routeA_probe1b_out.npz')
psi=d['psi']; b=d['b']; K=len(psi)-1
dd=np.load('scratch/routeA_probe1_out.npz')
g=dd['g']; e=dd['e']; h0=float(dd['h0'])

# Rigorous-style bound: |psi_n| <= sum_j |b_{n-j}-b_n| |g_j| + b_n |R_n|
# compute with ACTUAL g_j (which satisfy |g_j|<=0.4 j^-1.5) -> upper envelope U_n
abs_g=np.abs(g)
# suffix tail R_n bound: sum_{j>n}|g_j| <= sum 0.4 j^-1.5 tail = 0.4*2*n^-0.5 approx; use actual abs_g suffix
suf=np.cumsum(abs_g[::-1])[::-1]  # suf[n]=sum_{j>=n}|g_j|

print('n, |psi_n|, |psi_n|*n, |psi_n|*sqrt(n), UB_conv*n (should bound |psi|*n):')
for n in [1000,3000,10000,30000,60000,99999]:
    # convolution bound pieces with actual |g|
    js=np.arange(0,n+1)
    bdif=np.abs(b[n-js]-b[n])
    T1ub=np.sum(bdif*abs_g[js])
    Rn=suf[n+1] if n+1<=K else 0.0
    T2ub=b[n]*Rn
    ub=T1ub+T2ub
    print(f'  {n:6d} |psi|={abs(psi[n]):.4e} |psi|*n={abs(psi[n])*n:.4e} |psi|*sqrt={abs(psi[n])*math.sqrt(n):.4e} UB*n={ub*n:.4e} UB={ub:.3e}')

# Now the KEY test: does |psi_n|*n saturate or grow like sqrt(n)?
# print |psi_n|*n/sqrt(n)=|psi_n|*sqrt(n) already ~1.3e-4.
# Compare psi_n*n vs n^{1/2}: ratio psi_n*n / n^{1/2} = psi_n*sqrt(n)
print('\nDetailed: psi_n*sqrt(n) signed over n=50000..50100 step 1 (oscillation?):')
for n in range(50000,50040):
    print(f'  {n} {psi[n]*math.sqrt(n):+.5e}', end='  ')
    if (n-50000)%8==7: print()
print()
# autocorrelation-ish: is psi*sqrt(n) periodic in frac(n*rho)?
rho=1.0/math.log2(3.0)
ns=np.arange(30000,K+1)
v=psi[ns]*np.sqrt(ns)
fr=(ns*rho)%1
# bin means by frac(n*rho) decile
bins=np.linspace(0,1,11)
for i in range(10):
    m=(fr>=bins[i])&(fr<bins[i+1])
    if m.sum()>0:
        print(f'frac(n*rho) in [{bins[i]:.1f},{bins[i+1]:.1f}): mean psi*sqrt={v[m].mean():+.3e} count={m.sum()}')
