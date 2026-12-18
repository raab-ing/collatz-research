# High-precision minpoly degree search for period-4 B(z) over C.
# b_p from p4_cseq_mpfr30k collapse; B(z)=sum b_p z^p (b_0=0 convention of collapse;
# include b_0? collapse gives b[p] for p>=1; B(z)=sum_{p>=1}. Constant term handled
# by also allowing it -- here use B(z)=sum_{p>=0} with b[0]=0 as in p4_poly_extract).
import numpy as np, mpmath as mp, sys
mp.mp.dps=90
fn='p4_cseq_mpfr30k.txt'
data=np.loadtxt(fn)
NP=data.shape[0]-1
rho=mp.mpf('-0.1058925430250177153307918784')
Y01=1+mp.mpf('0.75')*rho
v5=[mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
b=[mp.mpf(0)]*(NP+1)
for p in range(1,NP+1):
    corr=sum(v5[j]*mp.mpf(str(data[p-1,j])) for j in range(5))
    b[p]=mp.mpf(str(data[p,1]))+Y01*corr
print('b built to p=%d; b_100=%s b_10000=%s'%(NP,mp.nstr(b[100],5),mp.nstr(b[10000],5)),flush=True)
def Bz(z):
    s=mp.mpf(0)
    for p in range(NP,0,-1): s=s*z+b[p]
    return s*z  # b0=0
# sample z on a few circles, build overdetermined real system, SVD smallest vec
def test_box(dz,dy,zs):
    ncols=(dz+1)*(dy+1)
    rows=[]
    for z in zs:
        B=Bz(z)
        zp=[z**i for i in range(dz+1)]; Bp=[B**j for j in range(dy+1)]
        row=[zp[i]*Bp[j] for j in range(dy+1) for i in range(dz+1)]
        rows.append([mp.re(x) for x in row]); rows.append([mp.im(x) for x in row])
    A=mp.matrix(rows)
    # normal equations smallest eigenvector via inverse iteration on AtA
    AtA=A.T*A
    # shift-invert: smallest eig of AtA ~ use mp.eig? do power on inverse approx via lu
    # simpler: use svd via mp.svd? mpmath has svd for matrices
    try:
        U,S,V=mp.svd(A)
        vec=[V[ncols-1,i] for i in range(ncols)]  # right sing vec smallest
        smin=S[ncols-1]
    except Exception as e:
        return None,str(e)
    # residual: ||A vec||
    Av=A*mp.matrix(vec)
    res=max(abs(x) for x in Av)
    # scale vec so max coeff=1
    mx=max(range(ncols),key=lambda i:abs(vec[i]))
    vec=[x/vec[mx] for x in vec]
    return (smin,res,vec),None
zs=[]
for r in (mp.mpf('0.5'),mp.mpf('0.7'),mp.mpf('0.85')):
    for k in range(10):
        th=2*mp.pi*k/10; zs.append(r*mp.e**(1j*th))
for dz,dy in [(4,3),(6,3),(4,4),(6,4),(8,4),(6,5),(8,5),(6,6),(8,6)]:
    out,err=test_box(dz,dy,zs)
    if err: print(f'({dz},{dy}): {err}',flush=True); continue
    smin,res,vec=out
    print(f'box({dz},{dy}) ncols={(dz+1)*(dy+1)}: smin={mp.nstr(smin,3)} Ares={mp.nstr(res,3)}',flush=True)

print('=== boundary refinement ===',flush=True)
for dz,dy in [(5,4),(4,5),(5,3),(3,4),(7,3),(4,6),(5,5),(6,4),(7,4),(8,3),(9,4),(10,4)]:
    out,err=test_box(dz,dy,zs)
    if err: print(f'({dz},{dy}): {err}',flush=True); continue
    smin,res,vec=out
    print(f'box({dz},{dy}) ncols={(dz+1)*(dy+1)}: smin={mp.nstr(smin,3)}',flush=True)
