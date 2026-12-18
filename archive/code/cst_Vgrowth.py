import numpy as np, math, sys
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA
def survival_table(T):
    K=2*T+8;M=T+8;koff=T+4
    Kg=np.arange(K)[:,None]-koff
    Mg=np.arange(M)[None,:]
    H=Kg-BETA*Mg
    pos=H>1e-12
    S=pos.astype(np.float64)
    for t in range(1,T+1):
        up=np.zeros_like(S);up[:-1,:]=S[1:,:]
        dn=np.zeros_like(S);dn[:,:-1]=S[:,1:]
        S=np.where(pos,(1-rho)*up+rho*dn,0.0)
    return S,koff,K,M
T=int(sys.argv[1]) if len(sys.argv)>1 else 700
S,koff,K,M=survival_table(T)
print('T=%d table %dx%d'%(T,K,M))
# extract S_T at target heights via nearest lattice point (k,m): h=k-m*beta
def S_at(h):
    # choose m so that k=h+m*beta is integer-ish and in range; try several m pick max S (best approx)
    best=None
    for m in range(0,M):
        k=h+m*BETA
        ki=int(round(k))
        if abs(k-ki)>0.02:continue
        kk=ki+koff
        if 0<=kk<K:
            v=S[kk,m]
            if best is None or v>best[0]:best=(v,h,ki,m,abs(k-ki))
    return best
# scan heights, print log10 S and implied V~S (common T^-1/2 factor cancels in ratios)
hs=np.arange(0.6,30.0,0.7)
prev=None
print('   h      S_T(h)      log10S    dlogS/dh')
for h in hs:
    r=S_at(h)
    if r is None:continue
    v=r[0]
    if v<=0:continue
    print('%7.3f  %.4e  %8.3f'%(h,v,math.log10(v)))
# check growth: fit log S vs h for h in [2,20] -> slope = kappa if exponential
vals=[]
for h in hs:
    r=S_at(h)
    if r and r[0]>0:vals.append((h,math.log(r[0])))
vals=np.array(vals)
mask=(vals[:,0]>=2)&(vals[:,0]<=20)
if mask.sum()>3:
    A=np.vstack([np.ones(mask.sum()),vals[mask,0]]).T
    c,_,_,_=np.linalg.lstsq(A,vals[mask,1],rcond=None)
    print('log S ~ a + b*h : b=%.4f -> kappa~%.4f (exp growth if |b| large)'%(c[1],-c[1]))
    # also fit log S vs log h (power law test)
    A2=np.vstack([np.ones(mask.sum()),np.log(vals[mask,0])]).T
    c2,_,_,_=np.linalg.lstsq(A2,vals[mask,1],rcond=None)
    print('log S ~ a + g*log h : g=%.3f (power-law exponent if ~1)'%c2[1])
