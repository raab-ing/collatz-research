"""Exploratory forward-backward memory profile and exact-path sampler.

This is numerical research code, not a certified artifact.  It computes exact
position-resolved mean memory contributions and samples uniform critical parent
paths using exact backward completion weights.
"""

import math,time
from array import array

def profile(k,d):
    n=k-1;t0=time.time()
    fw=[array('d',[0.0]*(d+1)) for _ in range(n+1)]
    minw=[0]*(n+1)
    for pos in range(1,n+1):
        ww=0
        while 3**ww<2**pos:ww+=1
        minw[pos]=ww
    fw[0][0]=1.0
    for pos in range(1,n+1):
        prev=fw[pos-1];cur=fw[pos]
        for w,v in enumerate(prev):
            if v==0:continue
            if w>=minw[pos]:cur[w]+=0.5*v
            if w+1<=d and w+1>=minw[pos]:cur[w+1]+=0.5*v
    bw=[array('d',[0.0]*(d+1)) for _ in range(n+1)]
    bw[n][d]=1.0
    for pos in range(n,0,-1):
        cur=bw[pos];prev=bw[pos-1]
        for w in range(d+1):
            v=0.0
            if w>=minw[pos]:v+=0.5*cur[w]
            if w+1<=d and w+1>=minw[pos]:v+=0.5*cur[w+1]
            prev[w]=v
    total=bw[0][0]
    scale=2.0**(-(k-d*math.log2(3)))
    contrib=[]
    for t in range(n):
        c=0.0;ft=fw[t];bt=bw[t+1]
        for w in range(min(t,d)+1):
            if w+1<=d:
                ways=0.5*ft[w]*bt[w+1]/total
                if ways:
                    c+=ways*scale*math.exp(t*math.log(2.0)-w*math.log(3.0))
        contrib.append(c)
    sm=sum(contrib)
    # Exact uniform samples from the backward completion weights.
    import random
    rng=random.Random(20250308)
    samples=[];middle80=[]
    for _ in range(4000):
        pos=0;w=0;mem=0.0;mid=0.0
        while pos<n:
            zmass=bw[pos+1][w] if w>=minw[pos+1] else 0.0
            omass=bw[pos+1][w+1] if (w+1<=d and w+1>=minw[pos+1]) else 0.0
            tot=zmass+omass
            bit=1 if rng.random()<omass/tot else 0
            if bit:
                inc=scale*math.exp(pos*math.log(2.0)-w*math.log(3.0))
                mem+=inc
                if 80<=pos<n-80:mid+=inc
                w+=1
            pos+=1
        mem+=0.5
        samples.append(mem);middle80.append(mid)
    samples.sort();middle80.sort()
    def quant(arr,q):return arr[min(len(arr)-1,int(q*len(arr)))]
    print('memory quantiles',[(q,quant(samples,q)) for q in [.1,.25,.5,.75,.9,.95,.99]])
    print('middle80 quantiles',[(q,quant(middle80,q)) for q in [.5,.9,.99]])
    print('k',k,'parent mean',sm,'with terminal',sm+0.5,'time',time.time()-t0)
    for radius in [1,2,3,5,10,20,40,80,160,320,640,1000]:
        if 2*radius>=n:continue
        edge=sum(contrib[:radius])+sum(contrib[-radius:])
        mid=sum(contrib[radius:-radius])
        print(radius,edge,mid,mid/(sm+0.5))
for kk,dd in [(485,306),(1539,971),(2593,1636)]:
    profile(kk,dd)
