# Algebraicity test v3: sample B(z) at COMPLEX z (|z|<1) on circles.
# B(z)=sum b_p z^p converges for |z|<1; complex phases make B(z) oscillate,
# so the design matrix z^i B^j is well-conditioned and only the true
# algebraic relation P(z,B)=0 gives ~0 residual.
import numpy as np
import mpmath as mp
mp.mp.dps = 50

data = np.loadtxt('p4_cseq_mpfr30k.txt')
rho = mp.mpf('-0.1058925430250177153307918784')
Y01 = 1 + mp.mpf('0.75')*rho
v = [mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
NP = data.shape[0]-1
b = np.zeros(NP+1)
for p in range(1, NP+1):
    corr = sum(v[j]*mp.mpf(float(data[p-1,j])) for j in range(5))
    b[p] = float(data[p,1] + Y01*corr)
b[0]=0.0
# trim tail where |b_p| negligible relative to max (search from p=1; b[0]=0)
mx=np.max(np.abs(b[1:]))
below=np.abs(b[1:])<mx*1e-15
Nuse=(int(np.argmax(below))+1) if np.any(below) else len(b)
Nuse=min(Nuse,len(b))
b=b[:Nuse]
print('Nuse=%d bmax=%.3e'%(Nuse,mx))

# sample z on circles: several radii x angles
zs=[]
for r in (0.55,0.7,0.82,0.9,0.95):
    for th in np.linspace(0,2*np.pi,24,endpoint=False):
        zs.append(r*np.exp(1j*th))
zs=np.array(zs)
# B(z) via Horner (complex) -- vectorize over z by processing all at once
# B = sum_p b_p z^p ; do chunked matrix: Z[k,p]=z_k^p too big; Horner loop over p
Bv=np.zeros(len(zs),dtype=complex)
for p in range(len(b)-1,0,-1):
    Bv=Bv*zs+b[p]
Bv=Bv*zs+b[0]
print('B(0.5)~%.5f  |B| range %.3f..%.3f'%(abs(Bv[0]),np.abs(Bv).min(),np.abs(Bv).max()))

def fit_box(dz,dy):
    ncols=(dz+1)*(dy+1)
    A=np.zeros((len(zs),ncols),dtype=complex)
    for k,z in enumerate(zs):
        Bz=Bv[k]
        zp=np.array([z**i for i in range(dz+1)])
        Bp=np.array([Bz**j for j in range(dy+1)])
        for j in range(dy+1):
            for i in range(dz+1):
                A[k,j*(dz+1)+i]=zp[i]*Bp[j]
    # complex least squares: use real embedding
    Ar=np.vstack([A.real,A.imag])
    U,S,Vt=np.linalg.svd(Ar,full_matrices=False)
    resid=S[-1]/S[0]
    nullity=int(np.sum(S<S[0]*1e-9))
    return resid,nullity,Vt[-1]

if __name__=='__main__':
    for (dz,dy) in [(2,2),(3,2),(3,3),(4,3),(4,4),(5,4),(5,5),(6,5),(6,6),(7,6),(8,6),(8,8),(10,8)]:
        ncols=(dz+1)*(dy+1)
        if ncols>=len(zs)-10:
            print(f'({dz},{dy}) skip ncols={ncols}'); continue
        r,n,v=fit_box(dz,dy)
        print(f'box dz={dz} dy={dy} ncols={ncols}: smin/smax={r:.3e} nullity={n}')
