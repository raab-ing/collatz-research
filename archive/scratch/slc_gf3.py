import numpy as np, math
RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO); SIG=math.sqrt(SIG2)
z=np.load('slc_rows_dense.npz'); ts=z['ts']; rows=z['rows']
zetas=np.round(np.arange(0.4,2.41,0.2),3)
def getbeta(NNU):
    degs={2:1,3:4,4:7,5:10,6:13}
    Ms=[];Zs=[];Ws=[]
    for i,m in enumerate(ts):
        m=int(m)
        for zz in zetas:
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
    bd=np.array([(zz,Pval(3,zz)/Pval(2,zz)) for zz in zetas])
    return bd
for nnu in [5,6]:
    bd=getbeta(nnu); np.save('slc_betaDW_n%d.npy'%nnu,bd)
    zt,bt=bd[:,0],bd[:,1]
    # fit A z^3+B z+C/z+D
    X=np.vstack([zt**3,zt,1/zt,np.ones_like(zt)]).T
    c,_,_,_=np.linalg.lstsq(X,bt,rcond=None)
    rms=np.sqrt(np.mean((X@c-bt)**2))
    print('NNU=%d polyfit z3=%.5f z=%.5f 1/z=%.5f const=%.5f rms=%.6f'%(nnu,*c,rms))
    # also without const
    X2=np.vstack([zt**3,zt,1/zt]).T; c2,_,_,_=np.linalg.lstsq(X2,bt,rcond=None)
    print('      no-const    z3=%.5f z=%.5f 1/z=%.5f rms=%.6f'%(c2[0],c2[1],c2[2],np.sqrt(np.mean((X2@c2-bt)**2))))
