"""SL-C verification: extract beta(zeta) and check O(m^-1) remainder.

q_m(0,J) = killed pinned prob, J = end up-count, endpoint clearance z = J - m*rho.
SL-C: q_m = F [1 + beta(zeta) m^{-1/2} + O(m^{-1})], zeta = z/(sigma sqrt m).
F_leading = V_desc(0) * (z/E[H+]) * (2 pi sig2)^-1/2 * m^-3/2 * exp(-z^2/(2 sig2 m)).
We normalize by F_leading and fit W = A [1 + b m^-1/2 + c m^-1] per zeta.
"""
import math, numpy as np, sys
sys.path.insert(0,'.')
from killed_pinned_dp import run_dp, RHO, SIG2, free_prob

SQ=math.sqrt(SIG2); INV_EH=3.45663  # 1/E[H+] slope of V_asc
C2PI=(2*math.pi*SIG2)**-0.5
VDESC0=1.0

def dist_at(nmax,rho,x,checkpoints):
    """DP returning dist rows at requested times."""
    CHK=sorted(checkpoints); rows={}; ci=0
    dist=np.zeros(nmax+2); dist[0]=1.0
    for t in range(1,nmax+1):
        nd=np.zeros(t+2)
        nd[0]=(1-rho)*dist[0]
        nd[1:t+1]=rho*dist[0:t]+(1-rho)*dist[1:t+1]
        b=int(math.floor(t*rho-x))+1
        if b>0: nd[:min(b,t+2)]=0.0
        dist=nd
        if ci<len(CHK) and t==CHK[ci]:
            rows[t]=dist.copy(); ci+=1
    return rows

def main():
    nmax=6000
    ms=list(range(800,6001,400))          # 800..6000 step 400 -> 14 pts
    rows=dist_at(nmax,RHO,0.0,ms)
    zetas=[0.15,0.3,0.45,0.6,0.8,1.0,1.2]
    print('SL-C extraction: W = q_m/F_leading, fit W=A(1+b m^-1/2 + c m^-1)')
    print('  (b ~ beta(zeta); using z/E[H+] leading profile, c_+ folded into b)')
    for zt in zetas:
        data=[]
        for m in ms:
            if m not in rows: continue
            dist=rows[m]
            target=m*RHO + zt*SQ*math.sqrt(m)
            J=int(round(target))
            if J<0 or J>=len(dist): continue
            z=J - m*RHO                      # ACTUAL clearance (h,a coset)
            zact=z/(SQ*math.sqrt(m))
            q=dist[J]
            if q<=0: continue
            F=VDESC0*(z*INV_EH)*C2PI*(m**-1.5)*math.exp(-z*z/(2*m*SIG2))
            if F<=0: continue
            data.append((m,zact,q/F))
        if len(data)<6:
            print('zeta=%.2f: only %d pts'%(zt,len(data))); continue
        mv=np.array([d[0] for d in data],float)
        W=np.array([d[2] for d in data])
        X=np.column_stack([np.ones(len(mv)),1/np.sqrt(mv),1/mv])
        cf,_,_,_=np.linalg.lstsq(X,W,rcond=None)
        pred=X@cf; res=np.max(np.abs(W-pred))
        # also 2-param (no 1/m) to see if 1/m needed
        X2=np.column_stack([np.ones(len(mv)),1/np.sqrt(mv)])
        c2,_,_,_=np.linalg.lstsq(X2,W,rcond=None)
        res2=np.max(np.abs(W-X2@c2))
        print('zeta_t=%.2f n=%d  A=%.4f b=%.4f c=%.2f res3=%.2e res2=%.2e  zact_range=%.2f-%.2f'%(
            zt,len(data),cf[0],cf[1],cf[2],res,res2,min(d[1] for d in data),max(d[1] for d in data)))

if __name__=='__main__':
    main()
