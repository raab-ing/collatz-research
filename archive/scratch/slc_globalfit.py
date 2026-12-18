import numpy as np, math
RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO); SIG=math.sqrt(SIG2)
z=np.load('slc_rows_dense.npz'); ts=z['ts']; rows=z['rows']
zetas=np.round(np.arange(0.4,2.21,0.2),3)
NNU=4
degs={2:1,3:4,4:7,5:10}
Ms=[]; Zs=[]; Ws=[]
for i,m in enumerate(ts):
    m=int(m)
    for zz in zetas:
        w=int(round(m*RHO+SIG*zz*math.sqrt(m)))
        if w<0 or w>=rows.shape[1]: continue
        qm=rows[i,w]
        if qm<=0: continue
        za=(w-m*RHO)/(SIG*math.sqrt(m))
        W=qm*m*math.exp(za*za/2)
        Ms.append(m); Zs.append(za); Ws.append(W)
Ms=np.array(Ms); Zs=np.array(Zs); Ws=np.array(Ws)
print('ndata',len(Ws))
cols=[]; names=[]
for nu in range(2,NNU+1):
    expo=-(nu-2)/2.0
    mmfac=Ms**expo if expo!=0 else np.ones_like(Ms)
    for k in range(degs[nu]+1):
        cols.append(Zs**k * mmfac); names.append((nu,k))
X=np.vstack(cols).T
coef,res,rank,sv=np.linalg.lstsq(X,Ws,rcond=None)
pred=X@coef; rms=np.sqrt(np.mean((Ws-pred)**2))/Ws.mean()
print('global fit rel rms=%.5f rank=%d ncol=%d'%(rms,rank,X.shape[1]))
def Pval(nu,zz):
    s=0.0
    for k in range(degs[nu]+1):
        idx=names.index((nu,k)); s+=coef[idx]*zz**k
    return s
print('zeta   P2       P3       beta=P3/P2')
bd=[]
for zz in zetas:
    p2=Pval(2,zz); p3=Pval(3,zz); bd.append((zz,p3/p2))
    print('%.2f  %8.4f %8.4f  %+.4f'%(zz,p2,p3,p3/p2))
np.save('slc_betaDW_global.npy',np.array(bd))
