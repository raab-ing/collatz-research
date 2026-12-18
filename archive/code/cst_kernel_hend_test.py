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
Ns=[481,1535,2589,3643,4697]
def pick(n,target):
    return round((n+target)/ALPHA)
# build bridges for 3 endpoint heights
bridges={}  # hend -> {n: B}
for target in [2.41,5.58,10.34]:
    hend=ALPHA*pick(Ns[0],target)-Ns[0]
    bridges[hend]={}
    print('=== hend=%.4f ==='%hend,flush=True)
    for n in Ns:
        d=pick(n,target)
        B=backB(n,d)
        bridges[hend][n]=B
        print('  n=%d d=%d h_end=%.4f done'%(n,d,ALPHA*d-n),flush=True)
def K(B,p,w):
    if w+1>=B.shape[1]:return float('nan')
    b0=B[p+1,w];b1=B[p+1,w+1]
    return b1/(b0+b1) if b0+b1>0 else float('nan')
# extract Kinf(h),c1(h) per hend; compare at matched h
print('\n=== Kinf(h) comparison across hend ===')
allh=set()
data={}  # (hend,h)->(Kinf,c1,c2)
for hend,Bs in bridges.items():
    for p in range(40,320,20):
        for th in [2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5,12,14,16,20]:
            w=int(round((p+th)/ALPHA));h=ALPHA*w-p
            pts=[]
            for n in Ns:
                k=K(Bs[n],p,w)
                if not math.isnan(k):pts.append((1.0/(n-p),1.0/(n-p)**2,k))
            if len(pts)<5:continue
            x1=np.array([a for a,_,_ in pts]);x2=np.array([b for _,b,_ in pts]);y=np.array([c for _,_,c in pts])
            A=np.vstack([np.ones(5),x1,x2]).T
            c,_,_,_=np.linalg.lstsq(A,y,rcond=None)
            data[(round(hend,2),round(h,2))]=(c[0],c[1],c[2])
            allh.add(round(h,2))
hends=sorted(set(k[0] for k in data))
print('hend rows, h cols; Kinf values:')
hs=sorted(allh)
hdr='h      '+' '.join('%8.2f'%e for e in hends)
print(hdr)
for h in hs:
    row='%-6.2f '%h
    for e in hends:
        v=data.get((e,h))
        row+=('%8.4f '%v[0]) if v else '        '
    print(row)
print('\nc1(h) values:')
print(hdr)
for h in hs:
    row='%-6.2f '%h
    for e in hends:
        v=data.get((e,h))
        row+=('%8.4f '%v[1]) if v else '        '
    print(row)
