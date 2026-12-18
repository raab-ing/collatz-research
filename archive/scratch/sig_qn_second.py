"""sig_qn_second.py — measure the O(1/n) relative coefficient of the killed
pinned probability q_n(0,y), i.e. test whether q_n = A n^{-3/2}(1 + r(y)/n + ...)
with r(y)=B(y)/A(y) bounded on compacts.

Handles quasi-periodicity by using the ACTUAL clearance y_n=J-n*rho and
regressing (M_n-1)*n against y_n over many (n,J); averages over the
quasi-periodic frac(n rho) noise by binning/least squares.

M_n(y) := q_n * n^{3/2} * exp(y^2/(2 sig2 n)) / (c_lat * V_asc(y)) ~ 1 + r(y)/n.
"""
import math, os
import numpy as np

RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO)
scr=os.path.dirname(os.path.abspath(__file__))
vg=np.load(os.path.join(scr,'V_renewal_grid.npy')); XG,VG=vg[0],vg[1]
def Vasc(y): return float(np.interp(y,XG,VG,left=VG[0],right=VG[-1]))
CLAT=0.828   # ~ (2 pi sig2)^-1/2 * lattice correction

def run_dp(nmax,rho,x):
    # returns dict n->dist (only at requested checkpoints we store)
    dist=np.zeros(nmax+2); dist[0]=1.0
    rows={}
    CHK=set(range(300,nmax+1,300))|{nmax}
    for t in range(1,nmax+1):
        nd=np.zeros(t+2)
        nd[0]=(1-rho)*dist[0]
        nd[1:t+1]=rho*dist[0:t]+(1-rho)*dist[1:t+1]
        b=int(math.floor(t*rho-x))+1
        if b>0: nd[:min(b,t+2)]=0.0
        dist=nd
        if t in CHK: rows[t]=dist.copy()
    return rows

if __name__=='__main__':
    nmax=6000; x=0.0
    rows=run_dp(nmax,RHO,x)
    data=[]   # (n, y, M-1)*n = r(y) estimate
    for n,dist in sorted(rows.items()):
        base=n*RHO
        # endpoints with clearance y in (0.2, 9): J = y - x + n rho... 
        # y = J - n rho + x  =>  J = y + n rho - x ; scan integer J
        for J in range(int(base)-int(12)-2, int(base)+int(12)+3):
            if J<0 or J>=len(dist): continue
            q=dist[J]
            if q<=0: continue
            y=J-n*RHO+x
            if y<0.2 or y>9.0: continue
            g=math.exp(-y*y/(2*n*SIG2))
            M=q*(n**1.5)*g/(CLAT*Vasc(y))
            data.append((n,y,(M-1.0)*n))
    data=np.array(data)
    print('n pts',len(data),'n range',data[:,0].min(),data[:,0].max())
    # bin by y, average r estimate over n (deep n only to reduce noise)
    for ylo,yhi in [(0.2,1),(1,2),(2,3),(3,5),(5,7),(7,9)]:
        sel=data[(data[:,1]>=ylo)&(data[:,1]<yhi)]
        if len(sel)==0: continue
        # restrict to larger n for less noise
        sel2=sel[sel[:,0]>3000]
        r=sel2[:,2] if len(sel2)>3 else sel[:,2]
        print(f'y in [{ylo},{yhi}): r~{np.mean(r):9.3f} +- {np.std(r):7.3f}  (n={len(r)})')
    # also: does (M-1)*n grow with n? check correlation with 1/n residual -> log?
    # print raw for a couple y
    for ylo,yhi in [(1,2),(4,5)]:
        sel=data[(data[:,1]>=ylo)&(data[:,1]<yhi)]
        sel=sel[np.argsort(sel[:,0])]
        print(f'\ny~{ylo}-{yhi}: (n, r_est) last 8:')
        for row in sel[-8:]:
            print('   n=%d y=%.3f r=%.3f'%(row[0],row[1],row[2]))
