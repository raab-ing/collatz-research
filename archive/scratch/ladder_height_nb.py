import numpy as np, math, sys
from numba import njit
RHO=1.0/math.log2(3.0)

@njit(cache=True)
def run(nmax):
    W=nmax+2
    d=np.zeros(W); d[0]=1.0
    nd=np.zeros(W)
    # H+ atoms: overshoot h=j'-t*rho in (0,~1.5). bin by index of h*1e6
    HB=4000000
    hcnt=np.zeros(HB); hsum=np.zeros(HB)
    Tplus=np.zeros(nmax+1)
    for t in range(1,nmax+1):
        thr=t*RHO
        pm=int(math.floor((t-1)*RHO))
        hi=min(pm,t-1)
        for j in range(0,hi+2): nd[j]=0.0
        mm=int(math.floor(thr))+1
        for j in range(0,hi+1):
            c=d[j]
            if c==0.0: continue
            # stay -> j
            if j>=mm:
                h=j-t*RHO; Tplus[t]+=c*(1-RHO)
                b=int(h*1000000.0); hcnt[b]+=c*(1-RHO); hsum[b]+=c*(1-RHO)*h
            else:
                nd[j]+=c*(1-RHO)
            # up -> j+1
            jp=j+1
            if jp>=mm:
                h=jp-t*RHO; Tplus[t]+=c*RHO
                b=int(h*1000000.0); hcnt[b]+=c*RHO; hsum[b]+=c*RHO*h
            else:
                nd[jp]+=c*RHO
        d,nd=nd,d
    return Tplus,hcnt,hsum

if __name__=='__main__':
    nmax=int(sys.argv[1]) if len(sys.argv)>1 else 400000
    Tplus,hcnt,hsum=run(nmax)
    nz=np.nonzero(hcnt)[0]
    hs=nz/1e6; pm=hcnt[nz]
    # use hsum for accurate h (bin center approx fine at 1e-6)
    hval=hsum[nz]/pm
    tot=pm.sum(); EH=(hval*pm).sum(); EH2=(hval*hval*pm).sum(); VH=EH2-EH*EH
    print('nmax',nmax,'sum T+=%.6f'%Tplus.sum(),'sum H=%.6f'%tot)
    print('E[H+]=%.6f Var=%.6f sd=%.6f'%(EH,VH,math.sqrt(VH)))
    print('distinct H+ atoms:',len(nz),'h range [%.5f,%.5f]'%(hval.min(),hval.max()))
    idx=np.argsort(-pm)[:10]
    for i in idx: print('   h=%.6f P=%.6f'%(hval[i],pm[i]))
    np.savez('ladder_height.npz',h=hval,p=pm,Tplus=Tplus)
