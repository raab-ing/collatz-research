"""Route-A probe 1d: decompose psi_n = T1 - b_n R_n and check which term gives n^{-1/2}."""
import math, numpy as np

d=np.load('scratch/routeA_probe1b_out.npz')
psi=d['psi']; b=d['b']; K=len(psi)-1
dd=np.load('scratch/routeA_probe1_out.npz')
g=dd['g']; phi=dd['phi']; e=dd['e']; h0=float(dd['h0'])

# tail sums R_n = sum_{j>n} g_j  (compute suffix sums)
G=np.cumsum(g[::-1])[::-1]   # G[n]=sum_{j>=n} g_j
# verify total ~0
print('total sum g =', g.sum(), ' suffix at n=K:', G[K])

def T1T2(n):
    # T1 = sum_{j=0}^n (b_{n-j}-b_n) g_j ; T2 = -b_n * R_n, R_n=sum_{j>n}g_j
    js=np.arange(0,n+1)
    t1=np.sum((b[n-js]-b[n])*g[js])
    Rn=G[n+1] if n+1<=K else 0.0
    t2=-b[n]*Rn
    return t1,t2,t1+t2

print('\nn, psi_n, T1, T2, T1*sqrt(n), T2*sqrt(n):')
for n in [1000,3000,10000,30000,60000,99999]:
    t1,t2,tot=T1T2(n)
    print(f'  {n:6d} psi={psi[n]:+.4e} T1={t1:+.4e} T2={t2:+.4e} | T1*sqrt={t1*math.sqrt(n):+.4e} T2*sqrt={t2*math.sqrt(n):+.4e}')

# also: partial sums of g and weighted sums
print('\npartial sum S(n)=sum_{j<=n} g_j and M(n)=sum j g_j:')
Sg=np.cumsum(g); jg=np.arange(K+1)*g
Mj=np.cumsum(jg)
for n in [1000,3000,10000,30000,60000,99999]:
    print(f'  n={n:6d} S(n)={Sg[n]:+.4e} M(n)={Mj[n]:+.4e} M(n)/n={Mj[n]/n:+.4e} S(n)*sqrt(n)={Sg[n]*math.sqrt(n):+.4e}')

# check |g_j| bound: max of |g_j|*j^1.5 in windows
print('\nmax |g_j|*j^1.5 in windows:')
for lo,hi in [(1,100),(100,1000),(1000,10000),(10000,100000)]:
    w=np.abs(g[lo:hi])*np.arange(lo,hi)**1.5
    print(f'  [{lo},{hi}]: max={w.max():.4f} argmax={lo+int(np.argmax(w))}')
# also |g_j|*j^2 growth check
w=np.abs(g)*np.arange(K+1)**2
print('max |g_j|*j^2 overall:', w[1:].max(), 'at', int(np.argmax(w[1:]))+1)
