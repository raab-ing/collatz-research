"""Position-tail scaling of memory contributions in the rho-measure positive bridge.

Numerical evidence for uniform integrability of the edge memory: measure how
mean memory contributed beyond absolute time T from each edge decays in T,
independently of total length n.
"""
import math,sys
ALPHA=math.log2(3.0);rho=1/ALPHA
def minw(t):return 0 if t==0 else math.floor(t/ALPHA)+1

def profile(n,wn):
    fw=[dict() for _ in range(n+1)]
    fw[0]={0:1.0}
    for t in range(1,n+1):
        mw=minw(t);cur={}
        for w,v in fw[t-1].items():
            if w>=mw:cur[w]=cur.get(w,0.0)+v*(1-rho)
            if w+1<=wn and w+1>=mw:cur[w+1]=cur.get(w+1,0.0)+v*rho
        fw[t]=cur
    bw=[dict() for _ in range(n+1)]
    bw[n]={wn:1.0}
    for t in range(n-1,-1,-1):
        cur={}
        mw1=minw(t+1)
        for w,v in bw[t+1].items():
            if w>=mw1:
                cur[w]=cur.get(w,0.0)+v*(1-rho)
                if w-1>=0:cur[w-1]=cur.get(w-1,0.0)+v*rho
        mw=minw(t)
        bw[t]={w:v for w,v in cur.items() if w>=mw}
    totf=fw[n].get(wn,0.0)
    contrib=[]
    for t in range(n):
        c=0.0
        for w,v in fw[t].items():
            if w+1<=wn:
                back=bw[t+1].get(w+1,0.0)
                if back>0:
                    H=ALPHA*w-t
                    c+=v*rho*back*2.0**(-H)
        contrib.append(c/totf)
    return contrib

for n,wn in [(484,306),(988,624),(1976,1247)]:
    c=profile(n,wn)
    total=sum(c)
    print(f'n={n} mean={total:.4f}')
    for T in [10,25,50,100,200,400,800]:
        if 2*T>=n:continue
        mid=sum(c[T:n-T])
        print(f'  T={T}: memory beyond T steps from edges = {mid:.4f} ({mid/total:.3f} of mean)')
    # also cumulative edge profile: contribution of first T steps
    print('  first-T cumulative:',[(T,round(sum(c[:T]),3)) for T in [25,50,100,200,400] if T<n//2])
    print('  last-T cumulative:',[(T,round(sum(c[n-T:]),3)) for T in [25,50,100,200,400] if T<n//2])
