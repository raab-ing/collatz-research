# Extract the minimal polynomial P(z,y) for period-4 B(z), box (4,3).
# Print coefficients, identify near-zero terms, try rational/Q(rho) recognition.
import numpy as np
import mpmath as mp
mp.mp.dps = 80
from mpmath import mpf, matrix, lu_solve, norm

data = np.loadtxt('p4_cseq_mpfr30k.txt')
rho = mp.mpf('-0.1058925430250177153307918784')
Y01 = 1 + mp.mpf('0.75')*rho
v5 = [mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
NP = data.shape[0]-1
b = [mp.mpf(0)]*(NP+1)
for p in range(1, NP+1):
    corr = sum(v5[j]*mp.mpf(str(data[p-1,j])) for j in range(5))
    b[p] = mp.mpf(str(data[p,1])) + Y01*corr
# b as mpf list

# sample complex z, compute B(z) in mpf precision
zs=[]
for r in (mpf('0.6'),mpf('0.75'),mpf('0.88')):
    for k in range(16):
        th=2*mp.pi*k/16
        zs.append(r*mp.e**(1j*th))
dz,dy=4,3
ncols=(dz+1)*(dy+1)
# Build overdetermined system in mpf: rows = 2 per z (real,imag), cols=ncols
rows=[]; rhs=[]
for z in zs:
    # B(z)=sum b_p z^p ; Horner
    Bz=mp.mpf(0)
    for p in range(len(b)-1,0,-1):
        Bz=Bz*z+b[p]
    Bz=Bz*z+b[0]
    # monomials z^i Bz^j
    zp=[z**i for i in range(dz+1)]
    Bp=[Bz**j for j in range(dy+1)]
    row=[zp[i]*Bp[j] for j in range(dy+1) for i in range(dz+1)]
    rows.append([mp.re(x) for x in row]); rhs.append(mp.mpf(0))
    rows.append([mp.im(x) for x in row]); rhs.append(mp.mpf(0))
# homogeneous: find null vector via SVD substitute -> use normal equations on A^T A
# Build A (48 x 20), find smallest eigenvector of A^T A (real symmetric 20x20)
A=matrix(rows)
AtA=A.T*A
# eigen via inverse iteration on smallest eigenvalue: solve (AtA - lam I)x=0
# use mp.eig? mpmath has eig for general; for symmetric use eigh if available
try:
    E,V=mp.eigh(AtA)
    lam=E[0]; vec=[V[i,0] for i in range(ncols)]
except Exception as e:
    print('eigh fail',e); raise
# normalize largest coeff to 1
mx=max(range(ncols),key=lambda i:abs(vec[i]))
vec=[x/vec[mx] for x in vec]
print('=== P(z,y) coefficients c_{ij}, row j=power of y, col i=power of z ===')
for j in range(dy+1):
    for i in range(dz+1):
        c=vec[j*(dz+1)+i]
        if abs(c)>mpf('1e-6'):
            print(f'  y^{j} z^{i}: {mp.nstr(c,20)}')
# residual check on fresh points
errs=[]
for z in zs[:5]:
    Bz=mp.mpf(0)
    for p in range(len(b)-1,0,-1): Bz=Bz*z+b[p]
    Bz=Bz*z+b[0]
    acc=sum(vec[j*(dz+1)+i]*(z**i)*(Bz**j) for j in range(dy+1) for i in range(dz+1))
    errs.append(abs(acc))
print('residuals:',[mp.nstr(e,3) for e in errs])
