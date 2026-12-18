# Algebraicity test v4: held-out validation + polynomial extraction.
# Fit P(z,y) on a subset of complex z-points; validate residual on held-out.
# A TRUE algebraic relation predicts held-out residual ~ data precision;
# overfitting noise predicts large held-out residual.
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
mx=np.max(np.abs(b[1:])); Nuse=len(b); b=b[:Nuse]

zs=[]
for r in (0.55,0.7,0.82,0.9,0.95):
    for th in np.linspace(0,2*np.pi,24,endpoint=False):
        zs.append(r*np.exp(1j*th))
zs=np.array(zs)
Bv=np.zeros(len(zs),dtype=complex)
for p in range(len(b)-1,0,-1):
    Bv=Bv*zs+b[p]
Bv=Bv*zs+b[0]

def design(zs_sub,Bv_sub,dz,dy):
    ncols=(dz+1)*(dy+1); A=np.zeros((len(zs_sub),ncols),dtype=complex)
    for k,(z,Bz) in enumerate(zip(zs_sub,Bv_sub)):
        zp=np.array([z**i for i in range(dz+1)])
        Bp=np.array([Bz**j for j in range(dy+1)])
        for j in range(dy+1):
            for i in range(dz+1):
                A[k,j*(dz+1)+i]=zp[i]*Bp[j]
    return A

def eval_poly(v,dz,dy,z,Bz):
    acc=0j
    for j in range(dy+1):
        for i in range(dz+1):
            acc+=v[j*(dz+1)+i]*(z**i)*(Bz**j)
    return acc

rng=np.random.default_rng(1)
perm=rng.permutation(len(zs))
fit_idx=perm[:90]; val_idx=perm[90:]

for (dz,dy) in [(3,3),(4,3),(4,4),(5,4),(5,5),(6,5)]:
    ncols=(dz+1)*(dy+1)
    A=design(zs[fit_idx],Bv[fit_idx],dz,dy)
    Ar=np.vstack([A.real,A.imag])
    U,S,Vt=np.linalg.svd(Ar,full_matrices=False)
    v=Vt[-1]
    # held-out residual
    ho=[abs(eval_poly(v,dz,dy,zs[k],Bv[k])) for k in val_idx]
    print(f'box ({dz},{dy}) ncols={ncols}: fit_smin={S[-1]/S[0]:.2e} heldout_max={max(ho):.2e} heldout_med={np.median(ho):.2e}')
