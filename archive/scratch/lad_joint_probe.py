"""Joint distribution of first descending ladder epoch T_1 and height H_1
for S_t = j_t - t*rho, j_t~Bin(t,rho).

Descending ladder epoch T_1 = first t>=1 with S_t<0  <=>  j_t <= floor(t*rho).
H_1 = -S_{T_1} = T_1*rho - j_{T_1}  in (0, rho].

DP over alive region j >= floor(t*rho)+1 (t>=1); j=0 alive at t=0.
Records joint (t, j_at_cross) -> H = t*rho - j.  Accumulates moments +
coarse 2D hist for independence test.
"""
import math, sys, numpy as np, time
from numba import njit

ALPHA=math.log2(3.0); rho=1.0/ALPHA
q_up=rho; q_stay=1.0-rho

@njit(cache=True)
def dp_joint(T, tbin, hdx):
    NBH=int(1.0/hdx)+2
    joint=np.zeros((T//tbin+2, NBH))
    marg_t=np.zeros(T+1)
    marg_h=np.zeros(NBH)
    ET=0.0; ET2=0.0; EH=0.0; EH2=0.0; ETH=0.0; tot=0.0
    dist=np.zeros(3); dist[0]=1.0     # t=0: j=0 only, len 3 is enough
    for t in range(0,T):
        Mt=int(math.floor(t*rho))
        lo=0 if t==0 else Mt+1
        M2=int(math.floor((t+1)*rho))
        nd=np.zeros(t+3)             # j up to t+1
        for j in range(lo, t+1):
            v=dist[j]
            if v==0.0: continue
            nd[j]+=q_stay*v           # eps=0: j stays
            nd[j+1]+=q_up*v           # eps=1: j+1
        tt=t+1
        for j in range(0, M2+1):      # absorbed: S_tt<0
            v=nd[j]
            if v==0.0: continue
            h=tt*rho - j
            tot+=v
            marg_t[tt]+=v
            hb=int(h/hdx)
            if 0<=hb<NBH:
                marg_h[hb]+=v
                joint[tt//tbin,hb]+=v
            ET+=v*tt; ET2+=v*tt*tt; EH+=v*h; EH2+=v*h*h; ETH+=v*tt*h
            nd[j]=0.0
        dist=nd
    return joint, marg_t, marg_h, np.array([tot,ET,ET2,EH,EH2,ETH])

if __name__=='__main__':
    T=int(sys.argv[1]) if len(sys.argv)>1 else 20000
    t0=time.time()
    joint,mt,mh,mom=dp_joint(T,10,0.005)
    print(f'DP done T={T} in {time.time()-t0:.0f}s; absorbed={mom[0]:.5f}')
    ET,ET2,EH,EH2,ETH=mom[1],mom[2],mom[3],mom[4],mom[5]
    cov=ETH-ET*EH; vt=ET2-ET*ET; vh=EH2-EH*EH
    print(f'E[T]={ET:.3f} sd={math.sqrt(max(vt,0)):.2f}  E[H]={EH:.5f} sd={math.sqrt(max(vh,0)):.5f}')
    print(f'cov={cov:.4f} corr={cov/math.sqrt(vt*vh) if vt*vh>0 else float("nan"):+.4f}')
    print('\nE[H|T in bin] (row-normalized, every ~12th):')
    hcent=(np.arange(joint.shape[1])+0.5)*0.005
    step=max(1,joint.shape[0]//12)
    for tb in range(0, joint.shape[0], step):
        row=joint[tb]; s=row.sum()
        if s>1e-9:
            print(f'  T~{tb*10:6d}: w={s:.4f} E[H|T]={np.dot(row,hcent)/s:.4f}')
    print('\nE[T|H in bin] (col-normalized, every ~12th):')
    tcent=(np.arange(joint.shape[0])+0.5)*10
    step=max(1,joint.shape[1]//12)
    for hb in range(0, joint.shape[1], step):
        col=joint[:,hb]; s=col.sum()
        if s>1e-9:
            print(f'  H~{hb*0.005:.3f}: w={s:.4f} E[T|H]={np.dot(col,tcent)/s:.1f}')
    np.savez('scratch/lad_joint.npz',joint=joint,marg_t=mt,marg_h=mh,mom=mom,tbin=10,hdx=0.005)
