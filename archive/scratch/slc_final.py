import numpy as np, math
RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO); SIG=math.sqrt(SIG2)
m3=RHO*(1-RHO)**3+(1-RHO)*(-RHO)**3
z=np.load('slc_rows_dense.npz'); ts=z['ts']; rows=z['rows']
# wide zeta grid; use NNU=6 global fit but restrict zeta<=2.0 for reliability, report beta_DW,beta_U
degs={2:1,3:4,4:7,5:10,6:13}
zetas=np.round(np.arange(0.25,2.41,0.15),3)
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
for nu in range(2,7):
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
bfree=m3/(6*SIG**3)
print('zeta   beta_DW    beta_free  beta_U')
res=[]
for zz in zetas:
    p2=Pval(2,zz);p3=Pval(3,zz);bd=p3/p2
    bf=bfree*(zz**3-3*zz); bu=bd-bf
    res.append((zz,bd,bf,bu)); print('%.2f  %+.4f  %+.4f  %+.4f'%(zz,bd,bf,bu))
res=np.array(res); np.save('slc_betaUW.npy',res)
# fit beta_U = A/z+Bz+C
zt,bu=res[:,0],res[:,3]
Xf=np.vstack([1/zt,zt,np.ones_like(zt)]).T;c,_,_,_=np.linalg.lstsq(Xf,bu,rcond=None)
print('beta_U fit A/z+Bz+C:',np.round(c,5),'rms',round(np.sqrt(np.mean((Xf@c-bu)**2)),6))
# c_+ estimate
EH=0.2894359255105862
print('c_+ from A/z coef: %.4f (theory E[H2]/2EH^2=%.4f)'%(c[0]*SIG/EH,0.0975541329/(2*EH**2)))
