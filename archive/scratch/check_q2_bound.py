import math, numpy as np
from numba import njit
RHO=1/math.log2(3); UC=RHO/(1-RHO)
H2=-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2); MU=2.0**H2
def frac(x): return x-math.floor(x)

@njit(cache=True)
def scan(targets, MU, RHO, UC):
    """single pass; at each t in targets compute K_t(0,eta_t)*t^1.5 for min clearance.
    y=eta_t -> w=floor(t*rho)+1 (m=0). Also try m=1 (w+1) for a second clearance."""
    Lmax=int(targets[-1])
    nT=len(targets)
    istarget=np.zeros(Lmax+1,dtype=np.bool_)
    for x in targets: istarget[int(x)]=True
    dp=np.zeros(Lmax+2); dp[0]=1.0
    # out arrays: nT*3 rows (mi=0,1,2)
    oT=np.zeros(nT*3); oY=np.zeros(nT*3); oK=np.zeros(nT*3); oM=np.zeros(nT*3,dtype=np.int64)
    oi=0
    for t in range(1,Lmax+1):
        nd=np.zeros(Lmax+2); thr=int(math.floor(t*RHO))+1
        for wp in range(thr,t+1):
            s=0.0
            if wp<=t-1: s+=dp[wp]
            if wp-1>=0: s+=dp[wp-1]
            nd[wp]=s/MU
        dp=nd
        if istarget[t]:
            f=t*RHO-math.floor(t*RHO)
            eta=1.0-f if f>1e-12 else 0.0
            w0=int(math.floor(t*RHO))+1
            for mi in (0,1,2):
                w=w0+mi
                if 0<=w<len(dp):
                    c=dp[w]; y=eta+mi
                    K=c*(UC**y)
                    oT[oi]=t; oY[oi]=y; oK[oi]=K*(t**1.5); oM[oi]=mi; oi+=1
    return oT[:oi],oY[:oi],oK[:oi],oM[:oi]

sig=math.sqrt(RHO*(1-RHO)); d=1/sig
print('sigma=%.4f d=%.4f UC=%.4f'%(sig,d,UC))
targets=[2000,4000,8000,16000,32000,64000]
oT,oY,oK,oM=scan(np.array(targets,dtype=np.int64),MU,RHO,UC)
for mi in (0,1,2):
    print('\n--- clearance index mi=%d ---'%mi)
    for j in range(len(oT)):
        if oM[j]!=mi: continue
        t=int(oT[j]); y=oY[j]; v=oK[j]
        N=1+int(y); M=y/sig
        print('L=%6d y=%.4f N=%d M=%.3f  K*L^1.5=%.5f'%(t,y,N,M,v))
