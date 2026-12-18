"""Extend probe1 to K=300000: e_j, g_j, psi_n in certificate range."""
import math, numpy as np, time
from numba import njit

ALPHA=math.log2(3.0); rho=1.0/ALPHA

@njit(cache=True)
def exp_series_numba(hk, N):
    """e = exp(sum_{k>=1} h_k z^k); hk[k]=k*h_k = a_k for our H= sum a_k z^k/k.
    e_n = (1/n) sum_{k=1}^n hk[k] e_{n-k}.  O(N^2)."""
    e=np.zeros(N+1); e[0]=1.0
    for n in range(1,N+1):
        s=0.0
        for k in range(1,n+1):
            s+=hk[k]*e[n-k]
        e[n]=s/n
    return e

@njit(cache=True)
def bcoeffs_numba(N):
    b=np.empty(N+1); b[0]=1.0; b[1]=0.5
    for m in range(1,N):
        b[m+1]=b[m]*(2.0*m+1)/(2.0*m+2)
    return b

def fft_convolve(a,b):
    n=len(a)+len(b)-1
    nfft=1<<int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(a,nfft)*np.fft.rfft(b,nfft),nfft)[:n]

if __name__=='__main__':
    d=np.load('scratch/pk_data_300k.npz'); p=d['p']; K=len(p)-1
    print('K=',K)
    a=p-0.5; a[0]=0.0
    hk=np.zeros(K+1); hk[1:]=a[1:]   # hk[k]=a_k (since h_k=a_k/k, k*h_k=a_k)
    t0=time.time()
    # warmup
    exp_series_numba(hk[:101],100); bcoeffs_numba(100)
    e=exp_series_numba(hk,K)
    print(f'exp_series {time.time()-t0:.0f}s')
    b=bcoeffs_numba(K)
    # g = coeffs of phi-1 = e^{-h0} e - 1 at 0
    h=np.zeros(K+1); h[1:]=a[1:]/np.arange(1,K+1)
    h0=float(np.sum(h[1:]))
    eh0=math.exp(-h0)
    g=eh0*e; g[0]-=1.0   # g_j = coeffs of phi-1
    print('h0_300k=',h0)
    t0=time.time(); psi=fft_convolve(b,g)[:K+1]
    print(f'conv {time.time()-t0:.0f}s')
    # diagnostics
    print('\npsi_n*sqrt(n), psi_n*n at large n:')
    for n in [50000,100000,150000,200000,250000,299999]:
        print(f'  n={n}: psi={psi[n]:+.4e} psi*sqrt={psi[n]*math.sqrt(n):+.4e} psi*n={psi[n]*n:+.4e}')
    for lo,hi in [(50000,100000),(100000,200000),(200000,299999)]:
        jj=np.arange(lo,hi); m=np.abs(psi[jj])>0
        s=np.polyfit(np.log(jj[m]),np.log(np.abs(psi[jj][m])),1)[0]
        print(f'  slope [{lo},{hi}]: {s:.3f}')
    # window means of psi*sqrt(n)
    print('\nwindow means psi*sqrt(n):')
    for lo,hi in [(50000,100000),(100000,150000),(150000,200000),(200000,250000),(250000,299999)]:
        w=psi[lo:hi]*np.sqrt(np.arange(lo,hi))
        print(f'  [{lo},{hi}]: mean={w.mean():+.4e} std={w.std():.2e}')
    np.savez('scratch/routeA_probe300k.npz',psi=psi,b=b,g=g,e=e,h0=np.array([h0]))
