import numpy as np, mpmath as mp
mp.mp.dps=90
data=np.loadtxt('p4_cseq_mpfr30k.txt')
NP=data.shape[0]-1
rho=mp.mpf('-0.1058925430250177153307918784')
Y01=1+mp.mpf('0.75')*rho
v5=[mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
b=[mp.mpf(0)]*(NP+1)
for p in range(1,NP+1):
    corr=sum(v5[j]*mp.mpf(str(data[p-1,j])) for j in range(5))
    b[p]=mp.mpf(str(data[p,1]))+Y01*corr
def Bz(z):
    s=mp.mpf(0)
    for p in range(NP,0,-1): s=s*z+b[p]
    return s*z
dz,dy=7,3
ncols=(dz+1)*(dy+1)
zs=[]
for r in (mp.mpf('0.5'),mp.mpf('0.7'),mp.mpf('0.85'),mp.mpf('0.4')):
    for k in range(12):
        th=2*mp.pi*k/12; zs.append(r*mp.e**(1j*th))
rows=[]
for z in zs:
    B=Bz(z)
    zp=[z**i for i in range(dz+1)]; Bp=[B**j for j in range(dy+1)]
    row=[zp[i]*Bp[j] for j in range(dy+1) for i in range(dz+1)]
    rows.append([mp.re(x) for x in row]); rows.append([mp.im(x) for x in row])
A=mp.matrix(rows)
U,S,V=mp.svd(A)
vec=[V[ncols-1,i] for i in range(ncols)]
mx=max(range(ncols),key=lambda i:abs(vec[i]))
vec=[x/vec[mx] for x in vec]
print('smin=',mp.nstr(S[ncols-1],3))
print('nonzero coeffs c_{i,j} (i=z-deg, j=y-deg):')
for j in range(dy+1):
    for i in range(dz+1):
        c=vec[j*(dz+1)+i]
        if abs(c)>mp.mpf('1e-30'):
            print(f'  z^{i} y^{j}: {mp.nstr(c,30)}')
