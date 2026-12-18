import numpy as np, math, sys
RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO); SIG=math.sqrt(SIG2)
z=np.load('slc_rows_dense.npz'); ts=z['ts']; rows=z['rows']
zetas=np.round(np.arange(0.4,2.41,0.2),3)
def run(NNU,zmax):
    degs={2:1,3:4,4:7,5:10,6:13}
    Ms=[];Zs=[];Ws=[]
    zzmax=min(zmax,zetas.max())
    for i,m in enumerate(ts):
        m=int(m)
        for zz in zetas:
            if zz>zzmax: continue
            w=int(round(m*RHO+SIG*zz*math.sqrt(m)))
            if w<0 or w>=rows.shape[1]: continue
            qm=rows[i,w]
            if qm<=0: continue
            za=(w-m*RHO)/(SIG*math.sqrt(m))
            W=qm*m*math.exp(za*za/2)
            Ms.append(m);Zs.append(za);Ws.append(W)
    Ms=np.array(Ms);Zs=np.array(Zs);Ws=np.array(Ws)
    cols=[];names=[]
    for nu in range(2,NNU+1):
        expo=-(nu-2)/2.0; mmf=Ms**expo if expo!=0 else np.ones_like(Ms)
        for k in range(degs[nu]+1):
            cols.append(Zs**k*mmf);names.append((nu,k))
    X=np.vstack(cols).T
    coef,_,rank,_=np.linalg.lstsq(X,Ws,rcond=None)
    def Pval(nu,zz):
        s=0.0
        for k in range(degs[nu]+1):
            idx=names.index((nu,k));s+=coef[idx]*zz**k
        return s
    pred=X@coef; rms=np.sqrt(np.mean((Ws-pred)**2))/Ws.mean()
    print('NNU=%d zmax=%.1f ndata=%d ncol=%d rank=%d relrms=%.2e'%(NNU,zzmax,len(Ws),X.shape[1],rank,rms))
    bd=[]
    for zz in zetas:
        if zz>zzmax: continue
        p2=Pval(2,zz);p3=Pval(3,zz);bd.append((zz,p3/p2))
        print('  z=%.2f beta=%+.4f'%(zz,p3/p2))
    return np.array(bd)
for nnu in [4,5,6]:
    run(nnu,2.4)
