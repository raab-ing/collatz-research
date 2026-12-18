# Minimal-degree scan for period-4 B(z) algebraicity, held-out validated.
import numpy as np
import mpmath as mp
mp.mp.dps=50
data=np.loadtxt('p4_cseq_mpfr30k.txt')
rho=mp.mpf('-0.105892543025017715330791878400477257830011758')
Y01=1+mp.mpf('0.75')*rho
v5=[mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
NP=data.shape[0]-1
b=np.zeros(NP+1)
for p in range(1,NP+1):
    corr=sum(v5[j]*mp.mpf(float(data[p-1,j])) for j in range(5))
    b[p]=float(data[p,1]+Y01*corr)
b[0]=0.0
# complex z samples
zs=[]
for r in (0.6,0.75,0.88,0.94):
    for th in np.linspace(0,2*np.pi,20,endpoint=False):
        zs.append(r*np.exp(1j*th))
zs=np.array(zs)
Bv=np.zeros(len(zs),dtype=complex)
for p in range(len(b)-1,0,-1): Bv=Bv*zs+b[p]
Bv=Bv*zs+b[0]
rng=np.random.default_rng(2); perm=rng.permutation(len(zs))
fi,vi=perm[:55],perm[55:]
def design(zs_,Bv_,dz,dy):
    n=(dz+1)*(dy+1); A=np.zeros((len(zs_),n),complex)
    for k,(z,Bz) in enumerate(zip(zs_,Bv_)):
        zp=z**np.arange(dz+1); Bp=Bz**np.arange(dy+1)
        for j in range(dy+1):
            for i in range(dz+1): A[k,j*(dz+1)+i]=zp[i]*Bp[j]
    return A
def epoly(v,dz,dy,z,Bz):
    return sum(v[j*(dz+1)+i]*z**i*Bz**j for j in range(dy+1) for i in range(dz+1))
print('dz dy  heldout_max')
for dz in range(1,9):
    for dy in range(1,6):
        n=(dz+1)*(dy+1)
        if n>=len(fi)-5: continue
        A=design(zs[fi],Bv[fi],dz,dy)
        Ar=np.vstack([A.real,A.imag])
        U,S,Vt=np.linalg.svd(Ar,full_matrices=False); v=Vt[-1]
        ho=max(abs(epoly(v,dz,dy,zs[k],Bv[k])) for k in vi)
        flag=' <== ALGEBRAIC' if ho<1e-12 else ''
        print(f'{dz:2d} {dy:2d}  {ho:.2e}{flag}')
