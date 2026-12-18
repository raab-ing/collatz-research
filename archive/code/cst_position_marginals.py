"""Fixed-position memory marginals in the rho-measure bridge.

The crux measurement: does c_n(t) converge to a summable meander marginal
mu(t) as n grows, or does the edge law have infinite mean memory?
"""
import numpy as np, math, json
ALPHA=math.log2(3.0);rho=1/ALPHA
def minw_arr(n):
    m=np.zeros(n+2,dtype=int)
    for t in range(1,n+2):m[t]=int(math.floor(t/ALPHA))+1
    return m

def contributions(n,wn):
    mw=minw_arr(n)
    W=wn+2
    fw=np.zeros((n+1,W))
    fw[0,0]=1.0
    for t in range(1,n+1):
        prev=fw[t-1];cur=fw[t]
        zmask=np.arange(W)>=mw[t]
        # zero bit: weight unchanged
        cur+= np.where(zmask,prev*(1-rho),0.0)
        # one bit: weight+1
        shifted=np.zeros(W);shifted[1:]=prev[:-1]*rho
        cur+=np.where(zmask,shifted,0.0)
    bw=np.zeros((n+1,W))
    bw[n,wn]=1.0
    for t in range(n-1,-1,-1):
        nxt=bw[t+1];cur=bw[t]
        zmask=(np.arange(W)>=mw[t+1])
        # predecessor weight w via zero-bit: contributes (1-rho)*nxt[w] if w valid at t+1
        cur+=np.where(zmask,nxt*(1-rho),0.0)
        # predecessor weight w via one-bit: w+1 must be valid at t+1: use shifted
        shift=np.zeros(W);shift[:-1]=nxt[1:]
        zmask2=(np.arange(W)+1>=mw[t+1])&(np.arange(W)+1<W)
        cur+=np.where(zmask2,shift*rho,0.0)
        # enforce positivity at time t
        posmask=np.arange(W)>=mw[t]
        cur*=posmask
    totf=fw[n,wn]
    c=np.zeros(n)
    ts=np.arange(n)
    for t in range(n):
        back=np.zeros(W);back[:-1]=bw[t+1,1:]
        weightidx=np.arange(W)
        H=ALPHA*weightidx-t
        vals=fw[t]*rho*back*(2.0**(-H))
        vals[weightidx+1>wn]=0
        c[t]=vals.sum()/totf
    return c

out={}
for n,wn in [(988,624),(1976,1247)]:
    c=contributions(n,wn)
    key=str(n)
    out[key]={}
    for t in [50,100,150,200,300,400,600,800]:
        if t<n//2:
            out[key][str(t)]=float(c[t])
    out[key]['mean']=float(c.sum())
    # window masses in fixed absolute windows
    for a,b in [(50,100),(100,200),(200,400),(400,800)]:
        if b<n//2:
            out[key][f'win{a}-{b}']=float(c[a:b].sum())
    print('done n',n)
print(json.dumps(out,indent=1))
