"""Fix F_asc normalization; also fit bU residual structure."""
import numpy as np, math, os
SCR = os.path.dirname(os.path.abspath(__file__))
RHO = math.log(2)/math.log(3)
SIG2 = RHO*(1-RHO); SIG = math.sqrt(SIG2)
KAP3 = RHO*(1-RHO)*(1-2*RHO)
EH = 0.2894359255105862; EH2=0.0975541329
C2PI=(2*math.pi*SIG2)**-0.5
KREN=EH2/(2*EH*SIG)
def logC(n,k): return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def pfree(m,w): return math.exp(logC(m,w)+w*math.log(RHO)+(m-w)*math.log(1-RHO))
va=np.load(os.path.join(SCR,'slc_Vasc_big.npz'));xs,Uv=va['xs'],va['U']
def Vasc(z): return float(np.interp(z,xs,Uv)) if z>0 else 1.0
z=np.load(os.path.join(SCR,'slc_rows_dense.npz'));ts,rows=z['ts'],z['rows']
zetas=np.round(np.arange(0.4,2.0,0.1),3)
series={zt:[] for zt in zetas}
for i,m in enumerate(ts):
    m=int(m);dist=rows[i]
    for zt in zetas:
        w=int(round(m*RHO+zt*SIG*math.sqrt(m)))
        if w<0 or w>=dist.shape[0]: continue
        qm=dist[w]
        if qm<=0: continue
        zz=w-m*RHO;za=zz/(SIG*math.sqrt(m))
        series[zt].append((m,zz,za,qm,pfree(m,w),qm/pfree(m,w)))
def fit3(mv,W):
    mv=np.asarray(mv,float);W=np.asarray(W,float)
    X=np.column_stack([np.ones(len(mv)),1/np.sqrt(mv),1/mv])
    cf,_,_,_=np.linalg.lstsq(X,W,rcond=None)
    return cf[0],cf[1],cf[2],np.max(np.abs(X@cf-W))
def H3(t): return t**3-3*t
bfcoef=KAP3/(6*SIG**3)
print('KREN=%.5f  bfreecoef=%.5f'%(KREN,bfcoef))
res=[]
for zt in zetas:
    S=series[zt]
    if len(S)<20: continue
    mv=np.array([s[0] for s in S],float);zz=np.array([s[1] for s in S])
    qm=np.array([s[3] for s in S]);pf=np.array([s[4] for s in S]);U=np.array([s[5] for s in S])
    Vz=np.array([Vasc(z_) for z_ in zz])
    gauss=np.exp(-zz*zz/(2*mv*SIG2))
    _,bpf,_,_=fit3(mv,pf*(2*math.pi*SIG2*mv)**0.5/gauss)
    _,bU,_,_=fit3(mv,U*mv/Vz)
    Fa=Vz*C2PI*(mv**-1.5)*gauss
    _,bp,_,_=fit3(mv,qm/Fa)
    bf=bfcoef*H3(zt)
    res.append((zt,bpf,bU,bp,bf))
    print('%.2f  bpf=%+.4f bU=%+.4f bp=%+.4f | bpf+bU=%+.4f diff=%+.4f | bf=%+.4f bU+Kz=%+.4f'%(
        zt,bpf,bU,bp,bpf+bU,bp-(bpf+bU),bf,bU+KREN*zt))
res=np.array(res);np.save(os.path.join(SCR,'slc_decomp2.npy'),res)
# fit bU = -K z + C + D/z  and  -K z + E
bu=res[:,2]; zt=res[:,0]
for mask_name,mask in [('all',np.ones(len(zt),bool)),('z>=0.9',zt>=0.9)]:
    X=np.column_stack([-zt[mask],np.ones(mask.sum()),1/zt[mask]])
    c,_,_,_=np.linalg.lstsq(X,bu[mask],rcond=None)
    r=np.sqrt(np.mean((X@c-bu[mask])**2))
    print('bU=-Kz+C+D/z on %s: K=%.4f C=%.4f D=%.4f rms=%.4f'%(mask_name,c[0],c[1],c[2],r))
    X2=np.column_stack([-zt[mask],np.ones(mask.sum())])
    c2,_,_,_=np.linalg.lstsq(X2,bu[mask],rcond=None)
    r2=np.sqrt(np.mean((X2@c2-bu[mask])**2))
    print('   bU=-Kz+C: K=%.4f C=%.4f rms=%.4f'%(c2[0],c2[1],r2))
