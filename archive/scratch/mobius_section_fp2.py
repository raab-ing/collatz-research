import numpy as np, math
from mobius_affine import load_sequences
from pdet_dp import ALPHA
m=400000
g,r,muarr=load_sequences(m); mu=muarr[:m]
nphi=256
phigrid=(np.arange(nphi)+0.5)/nphi
d=np.load('mobius_Mphi.npz'); M=d['Mnew'].copy(); rep_v=d['rep_v']
phj=(ALPHA*(np.arange(0,m-1)))%1.0
gseq=np.where(phj>=2-ALPHA,2,1).astype(np.int64)
idx_all=np.minimum((phj*nphi).astype(int),nphi-1)
xs_fit=np.array([0.90,0.95,0.98,0.99])
X=np.column_stack([xs_fit-1,(xs_fit-1)**2,(xs_fit-1)**3])
def build_Rseq(M):
    return gseq + M[idx_all]
def bwd_sec2(x,v,Rseq,N=250):
    w=0.5+0j; omx=1-x
    for j in range(v+N-1,v-1,-1):
        gj=gseq[j-1]; rj=Rseq[j-1]
        w=(1-w*omx*rj)/(x**gj)
    return w
def M_at_phase(v,Rseq):
    vals=np.array([bwd_sec2(x,v,Rseq) for x in xs_fit]).real
    coef,_,_,_=np.linalg.lstsq(X,vals-1,rcond=None)
    return coef[0]
for it in range(4):
    Rseq=build_Rseq(M)
    Mnew=M.copy()
    for b in range(nphi):
        if rep_v[b]>0: Mnew[b]=M_at_phase(int(rep_v[b]),Rseq)
    diff=np.abs(Mnew-M)
    print(f'iter{it}: max|dM|={diff.max():.2e} mean={diff.mean():.2e}')
    M=Mnew
np.savez('mobius_Mphi_conv.npz',phigrid=phigrid,M=M,rep_v=rep_v)
print('final M range',M.min(),M.max(),'mean',M.mean())
