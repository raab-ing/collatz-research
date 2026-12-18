"""Compute z_{L,y}=Z(L,w)/mu^L (raw twisted pinned kernel) and c_{L,y}=C(L,w)/mu^L.
Verify z has same L^{-3/2} quasi-periodic structure as c, and z/c=ET_{L,y}.
Twist a(S)=exp(-i*pi/18*3^{-S}), S=w-(L-1)rho at source."""
import math, numpy as np
from numba import njit

RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
TW=math.pi/18.0; LN3=math.log(3.0)

@njit(cache=True)
def run(Lmax, ytargets):
    nt=len(ytargets)
    zre=np.full((nt,Lmax+1),np.nan); zim=np.full((nt,Lmax+1),np.nan)
    cre=np.full((nt,Lmax+1),np.nan)
    # state arrays indexed by w
    ZR=np.zeros(Lmax+2); ZI=np.zeros(Lmax+2); CR=np.zeros(Lmax+2)
    ZR[0]=1.0; CR[0]=1.0   # z_{0,0}=c_{0,0}=1
    invmu=1.0/MU
    for L in range(1,Lmax+1):
        wmin=int(math.floor(L*RHO))+1; wmax=L
        wminp=(int(math.floor((L-1)*RHO))+1) if (L-1)>=1 else 0
        NZR=np.zeros(Lmax+2); NZI=np.zeros(Lmax+2); NCR=np.zeros(Lmax+2)
        for w in range(wmin,wmax+1):
            # predecessors wp in {w (stay), w-1 (up)}
            for wp in (w,w-1):
                if wp<0 or wp>L-1 or wp<wminp: continue
                cprev=CR[wp]
                if cprev==0.0: continue
                # twist at source (L-1,wp): S=wp-(L-1)rho
                S=wp-(L-1)*RHO
                if S>=30.0: fr=1.0; fi=0.0
                else:
                    ang=-TW*math.exp(-S*LN3)   # 3^{-S}=exp(-S ln3)
                    fr=math.cos(ang); fi=math.sin(ang)
                # count: c_{L,w} += mu^-1 c_{L-1,wp}
                NCR[w]+=cprev*invmu
                # twisted: z_{L,w} += mu^-1 z_{L-1,wp} * a(S)
                NZR[w]+=(ZR[wp]*fr-ZI[wp]*fi)*invmu
                NZI[w]+=(ZR[wp]*fi+ZI[wp]*fr)*invmu
        ZR,ZI,CR=NZR,NZI,NCR
        for iy in range(nt):
            yt=ytargets[iy]; w=int(round(L*RHO+yt))
            if w<wmin or w>wmax: continue
            y=w-L*RHO
            cre[iy,L]=CR[w]; zre[iy,L]=ZR[w]; zim[iy,L]=ZI[w]
    return zre,zim,cre

if __name__=='__main__':
    Lmax=4000
    yt=np.array([1.0,2.0,3.0,4.0,5.0,6.0,8.0])
    zre,zim,cre=run(Lmax,yt)
    np.savez('scratch/routeA_z_dp.npz',zre=zre,zim=zim,cre=cre,yt=yt,Lmax=Lmax)
    # z*L^1.5 and c*L^1.5 structure; z/c=ET
    for iy in range(len(yt)):
        zr=zre[iy]; zi=zim[iy]; cr=cre[iy]
        Ls=np.arange(Lmax+1)
        zmag=np.sqrt(zr**2+zi**2)
        d_z=zmag*Ls**1.5; d_c=cr*Ls**1.5
        idx=(Ls>1500)&(cr>0)
        et=np.sqrt((zr[idx]/cr[idx])**2+(zi[idx]/cr[idx])**2)
        print(f'y~{yt[iy]}: |z|L^1.5 range[{np.nanmin(d_z[idx]):.3f},{np.nanmax(d_z[idx]):.3f}] '
              f'cL^1.5[{np.nanmin(d_c[idx]):.3f},{np.nanmax(d_c[idx]):.3f}] |ET|~{np.nanmean(et):.3f}')
