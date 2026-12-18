import numpy as np, sys, csv
from math import lgamma
rho=1/np.log2(3.0)
# build V once
H=np.load('scratch/Hplus_first.npy')
XMAX=8.0;dx=0.0005;nb=int(XMAX/dx);xs=(np.arange(nb)+0.5)*dx
hist,_=np.histogram(H,bins=nb,range=(0,XMAX),density=True); f=hist
V=np.zeros(nb)
for i in range(nb):
    if i==0: V[0]=1.0/(1.0-dx*f[0]); continue
    V[i]=(1.0+dx*np.dot(V[i-1::-1],f[1:i+1]))/(1.0-dx*f[0])
def bridge_surv(k,d,s):
    sig=d/k; L=k-1-s; w0=d-2
    if w0<0 or L<1: return None
    dp=np.zeros(w0+2); dp[0]=1.0; qs=1.0-sig
    for t in range(1,L+1):
        bnd=(t*d)//k +1
        ndp=qs*dp + sig*np.concatenate([[0.0],dp[:-1]])
        if bnd<=w0+1: ndp[:bnd]=0.0
        dp=ndp
    lp=lgamma(L+1)-lgamma(w0+1)-lgamma(L-w0+1)+w0*np.log(sig)+(L-w0)*np.log(qs)
    return dp[w0]/np.exp(lp)
# records
recs={}
for row in csv.DictReader(open('data/cst-memory-family-scan-cert.csv')):
    k=int(row['length']); w0=int(row['prefix_weight']); recs[k]=w0+2
ks=sorted(recs)
lo,hi=int(sys.argv[1]),int(sys.argv[2])
sel=[k for k in ks if lo<=k<=hi]
SVALS=[3,8,15,25]
for k in sel:
    d=recs[k]
    for s in SVALS:
        r=bridge_surv(k,d,s)
        if r is None: continue
        L=k-1-s; Us=r*L
        xq=rho*(s+1)-2; Vq=float(np.interp(xq,xs,V))
        print(f'k={k} d={d} s={s}: U_s={Us:.4f} V={Vq:.4f} c={Us/Vq:.5f}',flush=True)
