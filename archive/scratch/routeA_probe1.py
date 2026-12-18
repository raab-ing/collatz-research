"""Route-A probe 1 (fixed): decay of psi_n = [z^n](1-z)^{-1/2}(phi(z)-1), phi=e^{H-h0}.

Uses FFT convolution. b_m via stable recurrence b_{m+1}=b_m(2m+1)/(2m+2).
"""
import math, numpy as np, time

ALPHA=math.log2(3.0); rho=1.0/ALPHA

def exp_series_coeffs(hcoef, N):
    """e = exp(sum_{k>=1} hcoef[k] z^k), hcoef[1..N]. e_n=(1/n) sum_{k=1}^n (k h_k) e_{n-k}."""
    e=np.zeros(N+1); e[0]=1.0
    kh=np.zeros(N+1)
    for k in range(1,N+1): kh[k]=k*hcoef[k]
    for n in range(1,N+1):
        e[n]=np.dot(kh[1:n+1], e[n-1::-1][:n])/n
    return e

def bcoeffs(N):
    b=np.empty(N+1); b[0]=1.0; b[1]=0.5
    for m in range(1,N):
        b[m+1]=b[m]*(2*m+1)/(2*m+2)
    return b

def fft_convolve(a,b):
    n=len(a)+len(b)-1
    nfft=1<<int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(a,nfft)*np.fft.rfft(b,nfft),nfft)[:n]

def main():
    t0=time.time()
    d=np.load('scratch/pk_data.npz'); p=d['p']; K=len(p)-1
    a=p-0.5; a[0]=0.0
    h=np.zeros(K+1); h[1:]=a[1:]/np.arange(1,K+1)
    h0=float(np.sum(h[1:]))
    print(f'K={K} h0_trunc={h0:.8f} load {time.time()-t0:.1f}s',flush=True)

    t0=time.time(); e=exp_series_coeffs(h,K)
    print(f'E coeffs {time.time()-t0:.1f}s',flush=True)

    eh0=math.exp(-h0)
    phi=e*eh0                      # phi(z)=exp(H-h0)=e^{-h0}E(z)
    g=np.zeros(K+1); g[0]=phi[0]-1.0; g[1:]=phi[1:]   # coeffs of phi-1
    # sanity: sum g should be ~0 (phi(1)=1)
    print(f'sum g_j (j<=K) = {g.sum():.3e}  (should ->0; tail ~K^-1/2)')

    t0=time.time(); b=bcoeffs(K)
    print(f'b coeffs {time.time()-t0:.1f}s',flush=True)

    t0=time.time(); psi=fft_convolve(b,g)[:K+1]
    print(f'fft conv {time.time()-t0:.1f}s',flush=True)

    print('\n== psi_n diagnostics ==')
    print('n, psi_n, |psi_n|*n^1.5, |psi_n|*n^2, sign:')
    for n in [10,30,100,300,1000,3000,10000,30000,60000,99999]:
        print(f'  {n:6d} {psi[n]:+.5e} {abs(psi[n])*n**1.5:.5e} {abs(psi[n])*n**2:.5e} {np.sign(psi[n]):+.0f}')
    for lo,hi in [(100,1000),(1000,10000),(10000,90000)]:
        jj=np.arange(lo,min(hi,K)+1); mask=np.abs(psi[jj])>0
        slope=np.polyfit(np.log(jj[mask]),np.log(np.abs(psi[jj][mask])),1)[0]
        print(f'  log-log slope psi_n [{lo},{hi}]: {slope:.3f}')

    # compare psi_n with direct formula: psi_n = sum b_{n-j} g_j  spot check small n
    n=50; direct=sum(b[n-j]*g[j] for j in range(n+1))
    print(f'spot check n=50: fft={psi[n]:.6e} direct={direct:.6e}')

    # q_n = e^{h0}(b_n+psi_n); true asymptotic c/sqrt(n), c=e^{h0}/sqrt(pi)
    c=math.exp(h0)/math.sqrt(math.pi)
    print(f'\nc = e^h0/sqrt(pi) = {c:.6f} (h0_trunc; true h0=0.16802 -> c=0.66742)')
    print('n, q_n(GF), q_n*sqrt(n), rel err vs c, b_n+psi_n vs b_n:')
    for n in [100,300,1000,3000,10000,30000,60000,99999]:
        qn=math.exp(h0)*(b[n]+psi[n])
        rel=qn*math.sqrt(n)/c-1
        print(f'  {n:6d} {qn:.6e} {qn*math.sqrt(n):.6f} rel={rel:+.3e}  psi/b={psi[n]/b[n]:+.3e}')

    np.savez('scratch/routeA_probe1_out.npz', e=e, phi=phi, psi=psi, b=b, g=g, h0=h0)

if __name__=='__main__':
    main()
