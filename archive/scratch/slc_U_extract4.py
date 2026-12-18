"""Extract beta_U / beta on the 100k dataset; control quasi-periodic factor via frac(m*rho) binning."""
import numpy as np, math, os
SCR=os.path.dirname(os.path.abspath(__file__))
RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO); SIG=math.sqrt(SIG2)
KAP3=RHO*(1-RHO)*(1-2*RHO)
EH=0.2894359255105862; EH2=0.0975541329; KREN=EH2/(2*EH*SIG)
C2PI=(2*math.pi*SIG2)**-0.5
def logC(n,k): return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def pfree(m,w): return math.exp(logC(m,w)+w*math.log(RHO)+(m-w)*math.log(1-RHO))
va=np.load(os.path.join(SCR,'slc_Vasc_big.npz'));xs,Uv=va['xs'],va['U']
def Vasc(z): return float(np.interp(z,xs,Uv)) if z>0 else 1.0
z=np.load(os.path.join(SCR,'slc_rows_100k.npz'));ts,rows=z['ts'],z['rows']
zetas=np.round(np.arange(0.5,2.0,0.1),3)
series={zt:[] for zt in zetas}
for i,m in enumerate(ts):
    m=int(m);dist=rows[i]
    for zt in zetas:
        w=int(round(m*RHO+zt*SIG*math.sqrt(m)))
        if w<0 or w>=dist.shape[0]: continue
        qm=dist[w]
        if qm<=0: continue
        zz=w-m*RHO;za=zz/(SIG*math.sqrt(m))
        series[zt].append((m,zz,za,qm,pfree(m,w),qm/pfree(m,w),zz/(SIG*math.sqrt(m))))
def fit3(mv,W):
    mv=np.asarray(mv,float);W=np.asarray(W,float)
    X=np.column_stack([np.ones(len(mv)),1/np.sqrt(mv),1/mv])
    cf,_,_,_=np.linalg.lstsq(X,W,rcond=None)
    return cf[0],cf[1],cf[2],np.max(np.abs(X@cf-W))
bfcoef=KAP3/(6*SIG**3)
print('100k checkpoints: ts',ts[0],'..',ts[-1],'n=',len(ts))
res=[]
for zt in zetas:
    S=series[zt]
    if len(S)<15: continue
    mv=np.array([s[0] for s in S],float);zz=np.array([s[1] for s in S])
    qm=np.array([s[3] for s in S]);pf=np.array([s[4] for s in S]);U=np.array([s[5] for s in S])
    Vz=np.array([Vasc(z_) for z_ in zz])
    gauss=np.exp(-zz*zz/(2*mv*SIG2))
    _,bpf,_,_=fit3(mv,pf*(2*math.pi*SIG2*mv)**0.5/gauss)
    _,bU,_,_=fit3(mv,U*mv/Vz)
    res.append((zt,bpf,bU))
    print('%.2f  bpf=%+.4f bU=%+.4f bU+Kz=%+.4f  bf=%+.4f'%(zt,bpf,bU,bU+KREN*zt,bfcoef*(zt**3-3*zt)))
res=np.array(res);np.save(os.path.join(SCR,'slc_decomp_100k.npy'),res)
# quasi-periodic check: residual of W=U*m/Vz after fit vs frac(m*rho)
zt=1.0;S=series[zt]
mv=np.array([s[0] for s in S],float);zz=np.array([s[1] for s in S])
qm=np.array([s[3] for s in S]);pf=np.array([s[4] for s in S]);U=np.array([s[5] for s in S])
Vz=np.array([Vasc(z_) for z_ in zz]);W=U*mv/Vz
A,b,c,_=fit3(mv,W);resid=W-(A+b/np.sqrt(mv)+c/mv)
fr=np.array([(m*RHO)%1 for m in mv])
order=np.argsort(fr)
print('\nzeta=1.0 quasi-periodic residual vs frac(m rho):')
for i in order: print('  frac=%.3f resid=%+.5f m=%d'%(fr[i],resid[i],mv[i]))
