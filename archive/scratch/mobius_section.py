import numpy as np, math
from mobius_affine import load_sequences
from pdet_dp import ALPHA
m=400000
g,r,muarr=load_sequences(m)
xs=np.array([0.2,0.35,0.5,0.6,0.65,0.7,0.75,0.85,0.95])
xs_c=np.array([0.6*np.exp(0.7j),0.6*np.exp(2.0j),0.7*np.exp(1.0j),0.5*np.exp(2.5j)])
xsall=np.concatenate([xs,xs_c]).astype(complex)
nx=len(xsall)
# vectorized over x: G shape (nx,), iterate v
G=np.ones(nx,dtype=complex)
# store checkpoints every 500 for v>=2000 -> ~800 rows; plus we want resid vs v -> store all? store every 200
chk_every=200; chk_start=2000
nchk=(m-chk_start)//chk_every+1
Gall=np.zeros((nchk,nx),dtype=complex); Vchk=np.zeros(nchk,dtype=int)
ci=0
omx=1.0-xsall
xg=np.power(xsall[None,:],g[:,None])  # too big? g length 399999 x nx13 -> 5.2M complex ~ 83MB ok but x**gv per element; do per-step instead
# precompute x^g for g in {1,2}: xg1=xs, xg2=xs^2
x1=xsall; x2=xsall**2
for v in range(1,m):
    gv=int(g[v-1]); rv=r[v-1]
    xg_v = x1 if gv==1 else x2
    al=-xg_v/(omx*rv); be=1.0/(omx*rv)
    G=al*G+be
    vv=v+1
    if vv>=chk_start and (vv-chk_start)%chk_every==0 and ci<nchk:
        Gall[ci]=G; Vchk[ci]=vv; ci+=1
print('stored',ci,'checkpoints')
Gall=Gall[:ci]; Vchk=Vchk[:ci]
phi=(ALPHA*(Vchk-1))%1.0
nb=60
bins=np.minimum((phi*nb).astype(int),nb-1)
Gsec=np.zeros((nx,nb),dtype=complex)
for b in range(nb):
    msk=bins==b
    if msk.sum()>0: Gsec[:,b]=Gall[:,msk].mean(0)
resid=np.zeros_like(Gall)
for i in range(ci): resid[i]=Gall[i]-Gsec[:,bins[i]]
np.savez('mobius_section.npz',Gall=Gall,resid=resid,xsall=xsall,Vchk=Vchk,phi=phi,Gsec=Gsec,bins=bins)
print('x            |resid| @v=10k 50k 100k 200k 399k  (med over nearby-phase? raw)')
for j,x in enumerate(xsall):
    # resid rows correspond to Vchk; find nearest
    def nearest(vv): return np.argmin(np.abs(Vchk-vv))
    rv=[abs(resid[nearest(vv),j]) for vv in [10000,50000,100000,200000,399000]]
    print(f'{x:10.3f} '+'  '.join(f'{v:.2e}' for v in rv))
