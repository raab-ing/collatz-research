"""det_record_check.py — verify O(1/L) remainder at actual record (k,s) points.

For each record (k,d) and s=3..15: L=k-1-s, m=d-2, x_L=m-L*rho.
C(L,m) via checkpointed windowed killed DP (one run per record, snapshots
at the 13 times L=k-1-s).  Then M_L = C L^{3/2}/(mu^L Pi(x_L)) and the
remainder  L*(M_L/NORM - K)  is checked for boundedness.
"""
import math, os, json
import numpy as np
from det_killed_dp import RHO, MU, LOGMU, UC, LOGUC, V_asc, logC_from_q

SIG2=RHO*(1-RHO); NORM=1.0/math.sqrt(2*math.pi*SIG2)

def ballot_dp_checkpoints(Lmax, times, jcap, A=80.0, B=10.0, rho=RHO):
    """windowed killed DP up to Lmax, snapshot dist (abs j array size jcap+1)
    at each t in `times`. Returns dict t->dist."""
    omr=1.0-rho
    dist=None; base=0
    snaps={}
    timeset=set(times)
    for t in range(1,Lmax+1):
        jlo=int(math.floor(t*rho))+1
        if jlo<1: jlo=1
        Wt=A+B*math.sqrt(t)
        jhi=min(jcap, int(math.ceil(jlo+Wt-1)))
        if jhi<jlo: jhi=jlo
        new=np.zeros(jhi-jlo+1)
        if dist is not None:
            olo=jlo-1; ohi=jhi
            oval=np.zeros(ohi-olo+1)
            s0=max(base,olo); s1=min(base+len(dist)-1,ohi)
            if s1>=s0:
                oval[s0-olo:s1-olo+1]=dist[s0-base:s1-base+1]
            jj=np.arange(jlo,jhi+1)
            new=rho*oval[jj-jlo]+omr*oval[jj-jlo+1]
        else:
            for kk,j in enumerate(range(jlo,jhi+1)):
                val=0.0
                if j-1==0: val+=rho
                if j==0: val+=omr
                new[kk]=val
        dist=new; base=jlo
        if t in timeset:
            out=np.zeros(jcap+1)
            for kk in range(len(dist)):
                j=base+kk
                if 0<=j<=jcap: out[j]=dist[kk]
            snaps[t]=out
    return snaps

def Pi(x): return math.exp(-x*LOGUC)*V_asc(x)

RECS=json.load(open('det_records_kd.json'))
# pick records spanning k
sel=[r for r in RECS if r[0] in (149,233,317,401,485,5755,7863,8917,9971,11025,20511,22619,23673,24727,75235,125743)]
# ensure (k,d) valid pairs from file
sel=[tuple(r) for r in sel]
K_EST=1.003
rows=[]
for k,d in sel:
    ss=list(range(3,16))
    Ls=[k-1-s for s in ss]
    Lmax=max(Ls); m=d-2
    jcap=int(math.ceil(Lmax*RHO))+14
    snaps=ballot_dp_checkpoints(Lmax, set(Ls), jcap=jcap)
    for s,L in zip(ss,Ls):
        dist=snaps[L]
        q=dist[m]
        if q<=0: continue
        xL=m-L*RHO
        logC=logC_from_q(L,m,q)
        logPi=-xL*LOGUC+math.log(V_asc(xL))
        M_L=math.exp(logC+1.5*math.log(L)-L*LOGMU-logPi)
        rows.append({'k':k,'d':d,'s':s,'L':L,'m':m,'xL':xL,'M_L':M_L,'M_over_NORM':M_L/NORM})
    print(f'k={k} done', flush=True)
json.dump(rows, open('det_record_rows.json','w'))
# analysis
import numpy as np
arr=[(r['L'],r['xL'],r['M_over_NORM'],r['s'],r['k']) for r in rows]
L=np.array([a[0] for a in arr],float); x=np.array([a[1] for a in arr]); y=np.array([a[2] for a in arr]); s=np.array([a[3] for a in arr]); kk=np.array([a[4] for a in arr])
dev=y-K_EST
Ld=dev*L
print('\n=== record-point remainder L*(M/N-K) ===')
print('max|L*dev| over all = %.1f'%np.max(np.abs(Ld)))
# per s
for sv in range(3,16):
    msk=s==sv
    print(f'  s={sv:2d}: max|Ldev|={np.max(np.abs(Ld[msk])):7.1f}  mean={np.mean(Ld[msk]):+8.1f}  n={msk.sum()}')
# print the largest-k rows
big=[r for r in rows if r['k']>=75235]
print('\nlarge-k record points (k,s,L,xL,M_over_NORM,L*dev):')
for r in sorted(big,key=lambda r:(r['s'],r['k']))[:40]:
    print(f"  k={r['k']:6d} s={r['s']:2d} L={r['L']:6d} xL={r['xL']:+.3f} M/N={r['M_over_NORM']:.5f} Ldev={r['L']*(r['M_over_NORM']-K_EST):+8.1f}")
