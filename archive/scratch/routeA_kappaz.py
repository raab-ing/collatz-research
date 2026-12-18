"""Verify z_{L,w} satisfies the kappa_z recurrence:
  L z_{L,w} = sum_{k=1}^L sum_{b=ceil(k rho)}^k  mu^{-k} f_{y'}[k][b]  z_{L-k,w-b}
where f_{y'}[k][b] = sum over {0,+1} paths length k with b ups of prod_{t=0}^{k-1} a(S_t),
S_t = y' + u_t - t*rho  (u_t ups after t steps), a(S)=exp(-i*pi/18*3^{-S}).
Untwisted check: a=1 -> f=binom(k,b), kappa_z=kappa=binom(k,b) mu^{-k}."""
import math, numpy as np
from math import comb

RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
TW=math.pi/18.0; LN3=math.log(3.0); VCUT=30.0

def afun(S):
    if S>=VCUT: return 1.0+0.0j
    ang=-TW*math.exp(-S*LN3)
    return complex(math.cos(ang),math.sin(ang))

def fseg(k, yprime):
    """f[t][u]: weighted count, t=0..k, u=0..t. twist of source state (t-1,u') applied on transition."""
    f=[[0j]*(k+1) for _ in range(k+1)]
    f[0][0]=1.0+0.0j
    for t in range(1,k+1):
        for u in range(0,t+1):
            val=0j
            # stay: source (t-1,u), clearance y'+u-(t-1)rho
            if u<=t-1 and f[t-1][u]!=0:
                val+=f[t-1][u]*afun(yprime+u-(t-1)*RHO)
            # up: source (t-1,u-1)
            if u-1>=0 and u-1<=t-1 and f[t-1][u-1]!=0:
                val+=f[t-1][u-1]*afun(yprime+(u-1)-(t-1)*RHO)
            f[t][u]=val
    return f[k]  # f[k][b] for b ups

# build z_{L,w} for L<=Lmax, all w (complex), normalized by mu^L
def build_z(Lmax):
    Z=[None]*(Lmax+1)
    Z[0]={0:1.0+0.0j}
    invmu=1.0/MU
    for L in range(1,Lmax+1):
        wmin=int(math.floor(L*RHO))+1
        prev=Z[L-1]; cur={}
        for wp,zp in prev.items():
            if zp==0: continue
            # twist at source (L-1,wp): S=wp-(L-1)rho
            a=afun(wp-(L-1)*RHO)
            for wn in (wp,wp+1):   # stay (w same) or up (w+1): w_p increments +1 w.p.rho
                # wait: w increments +1 (up) or 0 (stay). from wp, next w in {wp, wp+1}
                pass
        # redo properly below
        cur={}
        for wp,zp in prev.items():
            if zp==0: continue
            a=afun(wp-(L-1)*RHO)
            for wn in (wp,wp+1):
                if wn<wmin or wn>L: continue
                cur[wn]=cur.get(wn,0j)+zp*a*invmu
        Z[L]=cur
    return Z

if __name__=='__main__':
    # sanity: a=1 gives binom
    f1=fseg(5, 100.0)  # yprime large -> a~1
    print('fseg k=5 large-y (should be ~binom):', [round(abs(f1[b]),3) for b in range(6)],
          'binom:', [comb(5,b) for b in range(6)])
    Lmax=30
    Z=build_z(Lmax)
    # verify recurrence for sample (L,w)
    maxerr=0.0; worst=None
    for L in range(2,Lmax+1):
        for w,zlw in Z[L].items():
            lhs=L*zlw
            rhs=0j
            for k in range(1,L+1):
                bk0=math.ceil(k*RHO-1e-12)
                # b from bk0 to k ; predecessor wp=w-b must be valid at L-k
                for b in range(bk0,k+1):
                    wp=w-b
                    if wp<0: continue
                    if (L-k)==0:
                        if wp!=0: continue
                        zprev=1.0+0.0j
                    else:
                        zprev=Z[L-k].get(wp,0j)
                        if zprev==0: continue
                    yprime=wp-(L-k)*RHO
                    fk=fseg(k,yprime)
                    if b<len(fk):
                        rhs+=fk[b]*(MU**-k)*zprev
            err=abs(lhs-rhs)
            if err>maxerr: maxerr=err; worst=(L,w,lhs,rhs)
    print('max |Lz - sum kappa_z z| =',maxerr)
    if worst: print('worst at',worst[0],worst[1],'lhs',worst[2],'rhs',worst[3])
