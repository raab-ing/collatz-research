"""Refined SL-C decomposition.

Per zeta: extract
  bpf(zeta)  = m^-1/2 coeff of  p_free/[(2 pi sig2 m)^-1/2 e^{-z^2/2sig2m}]
  bU(zeta)   = m^-1/2 coeff of  U*m/V_asc(z)
  bp(zeta)   = m^-1/2 coeff of  q_m/F_asc
Check  bp =? bpf + bU ; compare bpf to Edgeworth  kappa3 H3/(6 sig^3).
"""
import numpy as np, math, os
SCR = os.path.dirname(os.path.abspath(__file__))
RHO = math.log(2)/math.log(3)
SIG2 = RHO*(1-RHO); SIG = math.sqrt(SIG2)
KAP3 = RHO*(1-RHO)*(1-2*RHO)          # = -0.06097592  (S-walk third cumulant)
EH = 0.2894359255105862
EH2 = 0.0975541329
C2PI = (2*math.pi*SIG2)**-0.5
KREN = EH2/(2*EH*SIG)                 # 0.34924 renewal constant coeff

def logC(n,k): return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def pfree(m,w):
    return math.exp(logC(m,w)+w*math.log(RHO)+(m-w)*math.log(1-RHO))

va = np.load(os.path.join(SCR,'slc_Vasc_big.npz')); xs,Uv = va['xs'],va['U']
def Vasc(z): return float(np.interp(z,xs,Uv)) if z>0 else 1.0

z = np.load(os.path.join(SCR,'slc_rows_dense.npz')); ts,rows = z['ts'],z['rows']
zetas = np.round(np.arange(0.4,2.0,0.1),3)
series={zt:[] for zt in zetas}
for i,m in enumerate(ts):
    m=int(m); dist=rows[i]
    for zt in zetas:
        w=int(round(m*RHO+zt*SIG*math.sqrt(m)))
        if w<0 or w>=dist.shape[0]: continue
        qm=dist[w]
        if qm<=0: continue
        zz=w-m*RHO; za=zz/(SIG*math.sqrt(m))
        series[zt].append((m,zz,za,qm,pfree(m,w),qm/pfree(m,w)))

def fit3(mv,W):
    mv=np.asarray(mv,float);W=np.asarray(W,float)
    X=np.column_stack([np.ones(len(mv)),1/np.sqrt(mv),1/mv])
    cf,_,_,_=np.linalg.lstsq(X,W,rcond=None)
    return cf[0],cf[1],cf[2],np.max(np.abs(X@cf-W))

def H3(t): return t**3-3*t
bfree_coef = KAP3/(6*SIG**3)
print('kappa3=%.6f  Edgeworth bfree coef=%.6f  (beta_free=%.4f*(z^3-3z))'%(KAP3,bfree_coef,bfree_coef))
print('K_ren=%.5f'%KREN)
print()
print('zeta   bpf      bU       bp      | bpf+bU   bp-(bpf+bU) | beta_free  bU+K*zeta')
res=[]
for zt in zetas:
    S=series[zt]
    if len(S)<20: continue
    mv=np.array([s[0] for s in S],float)
    zz=np.array([s[1] for s in S])
    qm=np.array([s[3] for s in S]); pf=np.array([s[4] for s in S]); U=np.array([s[5] for s in S])
    Vz=np.array([Vasc(z_) for z_ in zz])
    # p_free normalized
    gauss=np.exp(-zz*zz/(2*mv*SIG2))*(2*math.pi*SIG2*mv)**-0.5
    _,bpf,_,_=fit3(mv,pf/gauss)
    _,bU,_,_=fit3(mv,U*mv/Vz)
    Fa=Vz*C2PI*(mv**-1.5)*gauss
    _,bp,_,_=fit3(mv,qm/Fa)
    bf=bfree_coef*H3(zt)
    res.append((zt,bpf,bU,bp,bf))
    print('%.2f  %+.4f  %+.4f  %+.4f  |  %+.4f   %+.4f      |  %+.4f   %+.4f'%(
        zt,bpf,bU,bp,bpf+bU,bp-(bpf+bU),bf,bU+KREN*zt))
res=np.array(res); np.save(os.path.join(SCR,'slc_decomp.npy'),res)
