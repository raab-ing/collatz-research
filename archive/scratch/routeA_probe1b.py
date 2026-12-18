"""Route-A probe 1b: reload e/phi/g from routeA_probe1_out.npz, recompute b & psi correctly."""
import math, numpy as np, time

d=np.load('scratch/routeA_probe1_out.npz')
e=d['e']; phi=d['phi']; g=d['g']; h0=float(d['h0']); K=len(e)-1
print(f'loaded K={K} h0={h0:.8f}')

def bcoeffs(N):
    b=np.empty(N+1); b[0]=1.0; b[1]=0.5
    for m in range(1,N):
        b[m+1]=b[m]*(2*m+1)/(2*m+2)
    return b

b=bcoeffs(K)
# sanity
for m in (1,2,10,100,100000):
    print(f'b[{m}]={b[m]:.6e}  expect~{1/math.sqrt(math.pi*m):.6e}')

def fft_convolve(a,bb):
    n=len(a)+len(bb)-1
    nfft=1<<int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(a,nfft)*np.fft.rfft(bb,nfft),nfft)[:n]

psi=fft_convolve(b,g)[:K+1]
# spot check
for n in (5,50,500):
    direct=sum(b[n-j]*g[j] for j in range(n+1))
    print(f'spot n={n}: fft={psi[n]:.6e} direct={direct:.6e}')

print('\n== psi_n diagnostics (corrected) ==')
print('n, psi_n, |psi_n|*n^1.5, |psi_n|*n^2, sign:')
for n in [10,30,100,300,1000,3000,10000,30000,60000,99999]:
    print(f'  {n:6d} {psi[n]:+.5e} {abs(psi[n])*n**1.5:.5e} {abs(psi[n])*n**2:.5e} {np.sign(psi[n]):+.0f}')
for lo,hi in [(100,1000),(1000,10000),(10000,90000)]:
    jj=np.arange(lo,min(hi,K)+1); mask=np.abs(psi[jj])>0
    slope=np.polyfit(np.log(jj[mask]),np.log(np.abs(psi[jj][mask])),1)[0]
    print(f'  log-log slope psi_n [{lo},{hi}]: {slope:.3f}')

c=math.exp(h0)/math.sqrt(math.pi)
print(f'\nc_trunc={c:.6f}')
print('n, q_n, q_n*sqrt(n), rel err vs c:')
for n in [100,300,1000,3000,10000,30000,60000,99999]:
    qn=math.exp(h0)*(b[n]+psi[n])
    rel=qn*math.sqrt(n)/c-1
    print(f'  {n:6d} {qn:.6e} {qn*math.sqrt(n):.6f} rel={rel:+.3e}')

np.savez('scratch/routeA_probe1b_out.npz', psi=psi, b=b)
