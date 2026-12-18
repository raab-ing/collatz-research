import numpy as np, math, sys
ALPHA=math.log2(3.0);rho=1/ALPHA;beta=ALPHA-1
def minw_arr(n):
    out=np.zeros(n+2,dtype=int)
    for p in range(1,n+2):
        w=0
        while 3**w<2**p:w+=1
        out[p]=w
    return out
def backB(n,d):
    mw=minw_arr(n);WMAX=d+3
    B=np.zeros((n+1,WMAX));B[n,d]=1.0
    widx=np.arange(WMAX)
    for p in range(n-1,-1,-1):
        m=mw[p+1];nxt=B[p+1];cur=B[p]
        cur[:]+=np.where(widx>=m,nxt,0.0)
        shifted=np.zeros(WMAX);shifted[:-1]=nxt[1:]
        cur[:]+=np.where(widx+1>=m,shifted,0.0)
        s=cur.sum()
        if s>0:cur/=s
    return B
# proven regime: moderate bridges, p small => r=n-p large & spread via n
def pick(n,target):return round((n+target)/ALPHA)
Ns=[481,1535,2589,3643,4697]
target=0.83
Bs={}
for n in Ns:
    d=pick(n,target);Bs[n]=backB(n,d)
    print('built n=%d d=%d hend=%.3f'%(n,d,ALPHA*d-n),flush=True)
def K(B,p,w):
    if w+1>=B.shape[1]:return float('nan')
    b0=B[p+1,w];b1=B[p+1,w+1]
    return b1/(b0+b1) if b0+b1>0 else float('nan')
# dense p sweep: for each th collect all (r,K,h)
print('\nh      Kinf      c1        c1+h*rho?   c1/(-rho)  c2')
allrows=[]
for th in np.arange(2.0,30.0,1.0):
    pts=[]
    for n,B in Bs.items():
        for p in range(20,min(n-30,340),3):
            w=int(round((p+th)/ALPHA));h=ALPHA*w-p
            if abs(h-th)>0.30:continue
            k=K(B,p,w)
            if not math.isnan(k):pts.append((n-p,k,h))
    if len(pts)<8:continue
    r=np.array([a for a,_,_ in pts],float);y=np.array([b for _,b,_ in pts])
    hh=float(np.mean([c for _,_,c in pts]))
    x=1.0/r
    A=np.vstack([np.ones(len(x)),x,x*x]).T
    c,_,_,_=np.linalg.lstsq(A,y,rcond=None)
    allrows.append((hh,c[0],c[1],c[2],len(pts)))
    print('%6.2f  %.5f  %9.4f  %9.4f   %8.4f  %9.4f  n=%d'%(hh,c[0],c[1],c[1]+rho*hh,c[1]/(-rho),c[2],len(pts)))
np.save('c1rows.npy',np.array(allrows))
