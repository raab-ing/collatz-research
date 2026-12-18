import numpy as np, math, sys
p=1.0/math.log2(3.0); N=int(sys.argv[1]) if len(sys.argv)>1 else 30000
pmf=np.array([1.0])
ws=np.zeros(N+2)
for k in range(1,N+1):
    j=int(math.floor(k*p))
    ws[k]=pmf[j] if j<len(pmf) else 0.0
    old=pmf
    new=np.zeros(len(old)+1)
    new[:len(old)]=(1-p)*old
    new[1:]+=p*old
    pmf=new
print('ws[1:6]',ws[1:6])
print('ws[9999:10001]',ws[9999:10001])
print('sum ws[2:N+1]=',ws[2:N+1].sum())
np.save('audit_wk2.npy',ws)
sig2=p*(1-p); sig=math.sqrt(sig2); phi0=1/math.sqrt(2*math.pi)
zeta_half=-1.4603545088095868
k=np.arange(1,N+1)
br=sig2*ws[1:N+1]-sig*phi0/np.sqrt(k)
print('bracket terms k=1,2,3,10,100,1000,N:',br[0],br[1],br[2],br[9],br[99],br[999],br[N-1])
print('bracket sum k<=N =',br.sum())
delta=(1-2*p)/6 - sig*phi0*zeta_half - br.sum()
print('delta partial (k<=N, no tail) =',delta)
