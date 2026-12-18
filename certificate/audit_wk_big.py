import numpy as np, math, sys, time
p=1.0/math.log2(3.0); N=int(sys.argv[1]) if len(sys.argv)>1 else 200000
pmf=np.array([1.0]); ws=np.zeros(N+2); t0=time.time()
for k in range(1,N+1):
    j=int(math.floor(k*p))
    ws[k]=pmf[j] if j<len(pmf) else 0.0
    old=pmf; new=np.zeros(len(old)+1)
    new[:len(old)]=(1-p)*old; new[1:]+=p*old; pmf=new
    if k%20000==0: print('k=%d %.0fs'%(k,time.time()-t0),flush=True)
np.save('audit_wk_big.npy',ws)
sig2=p*(1-p); sig=math.sqrt(sig2); phi0=1/math.sqrt(2*math.pi)
zeta_half=-1.4603545088095868
k=np.arange(1,N+1)
br=sig2*ws[1:N+1]-sig*phi0/np.sqrt(k)
S=br.sum()
delta=(1-2*p)/6 - sig*phi0*zeta_half - S
print('N=%d bracket sum=%.6f delta_partial=%.8f'%(N,S,delta))
print('tail est: br_N=%.3e -> tail~2*br_N*N=%.2e'%(br[N-1],2*abs(br[N-1])*N))
