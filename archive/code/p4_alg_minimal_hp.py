# Minimal-degree scan, HIGH precision: B(z) from 200-bit cseq via mpf Horner.
# float64 SVD on the design matrix; B(z) accurate to ~1e-40 so residuals
# <1e-13 are meaningful (true relation) vs >1e-11 (no relation).
import numpy as np
import mpmath as mp
mp.mp.dps=60
data=np.loadtxt('p4_cseq_mpfr.txt',dtype=str)
rho=mp.mpf('-0.105892543025017715330791878400477257830011758')
f=lambda x:x**3+3*x**2+mp.mpf(39)/4*x+1; fp=lambda x:3*x**2+6*x+mp.mpf(39)/4
for _ in range(40): rho=rho-f(rho)/fp(rho)
Y01=1+mp.mpf('0.75')*rho
v5=[mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
NP=data.shape[0]-1
b=[mp.mpf(0)]*(NP+1)
for p in range(1,NP+1):
    rp=[mp.mpf(data[p,j]) for j in range(5)]
    rm=[mp.mpf(data[p-1,j]) for j in range(5)]
    b[p]=rp[1]+Y01*sum(v5[j]*rm[j] for j in range(5))
# complex z samples (mpf)
zs=[]
for r in (mp.mpf('0.6'),mp.mpf('0.75'),mp.mpf('0.88'),mp.mpf('0.94')):
    for k in range(20):
        th=2*mp.pi*k/20
        zs.append(r*mp.e**(1j*th))
# B(z) via mpf Horner
Bv=[]
for z in zs:
    Bz=mp.mpf(0)
    for p in range(len(b)-1,0,-1): Bz=Bz*z+b[p]
    Bz=Bz*z+b[0]
    Bv.append(Bz)
# convert to complex double for SVD
zc=[complex(z) for z in zs]; Bc=[complex(x) for x in Bv]
rng=np.random.default_rng(3); perm=rng.permutation(len(zc))
fi,vi=perm[:60],perm[60:]
def design(idx,dz,dy):
    n=(dz+1)*(dy+1); A=np.zeros((len(idx),n),complex)
    for row,k in enumerate(idx):
        z,Bz=zc[k],Bc[k]
        zp=z**np.arange(dz+1); Bp=Bz**np.arange(dy+1)
        for j in range(dy+1):
            for i in range(dz+1): A[row,j*(dz+1)+i]=zp[i]*Bp[j]
    return A
def epoly(v,dz,dy,z,Bz):
    return sum(v[j*(dz+1)+i]*z**i*Bz**j for j in range(dy+1) for i in range(dz+1))
print('minimal-degree scan (mpf B(z))')
for dz in range(1,7):
    for dy in range(1,6):
        n=(dz+1)*(dy+1)
        if n>=len(fi)-5: continue
        A=design(fi,dz,dy); Ar=np.vstack([A.real,A.imag])
        U,S,Vt=np.linalg.svd(Ar,full_matrices=False); v=Vt[-1]
        ho=max(abs(epoly(v,dz,dy,zc[k],Bc[k])) for k in vi)
        flag=' <== ALG' if ho<1e-13 else ''
        print(f'dz={dz} dy={dy} n={n}: heldout={ho:.2e}{flag}')
