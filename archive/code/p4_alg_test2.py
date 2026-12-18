# Numerical algebraicity test for period-4 defect GF B(z)=sum b_p z^p,
# via point-evaluation: compute B(z_k) for many z_k in (0,1), then solve
# sum_{i<=dz,j<=dy} c_{ij} z_k^i B(z_k)^j = 0 for the c_{ij}. Overdetermined
# least-squares; ~0 residual => algebraic of degree <=(dz,dy).
import numpy as np
import mpmath as mp
mp.mp.dps = 50

# ---- assemble b_p from cseq (rank-one collapse; verified -> A0=-2.767) ----
data = np.loadtxt('p4_cseq_mpfr30k.txt')
rho = mp.mpf('-0.1058925430250177153307918784')
Y01 = 1 + mp.mpf('0.75')*rho
v = [mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
NP = data.shape[0]-1
b = np.zeros(NP+1)
for p in range(1, NP+1):
    corr = sum(v[j]*mp.mpf(float(data[p-1,j])) for j in range(5))
    b[p] = float(data[p,1] + Y01*corr)
print('assembled b_p, NP=%d, b_1=%.4e b_100=%.4e'%(NP,b[1],b[100]))

# B(z) = sum b_p z^p ; evaluate at z_k via direct sum (b_p ~ p^-5/2 decays)
def Bval(z, N=None):
    N = N or len(b)
    # sum in float64; b_p tiny at large p -> truncate when negligible
    zz = np.float64(z)
    # vectorized partial sums for speed on grid
    return None

# Precompute powers for a grid of z_k
zs = np.linspace(0.30, 0.97, 400)
# B(z_k): sum_{p} b_p z_k^p ; do it with cumulative Horner per z (400*30000=12M ok)
Bvals = np.zeros(len(zs))
for k,z in enumerate(zs):
    # Horner from the tail: sum b_p z^p
    s = 0.0
    # iterate p descending for stability
    for p in range(len(b)-1, 0, -1):
        s = s*z + b[p]
    s = s*z + b[0]
    Bvals[k] = s
print('B(0.5)=%.6f B(0.9)=%.6f B(0.97)=%.6f'%(Bvals[zs.tolist().index(0.5)] if 0.5 in zs else Bvals[100], Bvals[-20], Bvals[-1]))

# algebraic fit: unknowns c_{ij}; equation per z_k
def fit_box(dz, dy):
    ncols=(dz+1)*(dy+1)
    A=np.zeros((len(zs),ncols))
    for k,z in enumerate(zs):
        Bz=Bvals[k]
        # powers z^i and Bz^j
        zp=np.array([z**i for i in range(dz+1)])
        Bp=np.array([Bz**j for j in range(dy+1)])
        # row = z^i * Bz^j  (i index varies fastest? use j*(dz+1)+i)
        for j in range(dy+1):
            for i in range(dz+1):
                A[k,j*(dz+1)+i]=zp[i]*Bp[j]
    # least squares null vector: smallest right singular vector
    U,S,Vt=np.linalg.svd(A,full_matrices=False)
    v=Vt[-1]
    resid=S[-1]/S[0]
    # count near-zero singular values
    nullity=np.sum(S<S[0]*1e-8)
    return resid,nullity,v,S

if __name__=='__main__':
    for (dz,dy) in [(3,3),(4,3),(4,4),(5,4),(6,4),(5,5),(6,5),(6,6),(7,6),(8,6),(7,7),(8,7),(8,8)]:
        ncols=(dz+1)*(dy+1)
        if ncols>=len(zs)-5: 
            print(f'({dz},{dy}) skip ncols={ncols}'); continue
        r,n,v,S=fit_box(dz,dy)
        print(f'box dz={dz} dy={dy} ncols={ncols}: smin/smax={r:.3e} nullity={n}')
