"""DD scan accumulating ADDITIVE MEMORY sums (no rotation) — measures the
mean memory of boundary-lane-pinned ensembles directly, the simplest
certificate observable. memory increment per inc-step at height h: 2^{-h/Q}.
State per lane: count (dd) + memory-sum (dd). mean memory = memsum/count.
Usage: python tools/dd_mem_scan.py P Q input.txt out.csv [maxpos]"""
import numpy as np, sys, time, math

def two_sum(a,b):
    s=a+b
    bb=s-a
    err=(a-(s-bb))+(b-bb)
    return s,err

P,Q=int(sys.argv[1]),int(sys.argv[2])
inp=sys.argv[3]; outcsv=sys.argv[4]
maxpos_override=int(sys.argv[5]) if len(sys.argv)>5 else None
lines=open(inp).read().split('\n')
maxLen,maxWeight=map(int,lines[0].split())
minw=list(map(int,lines[1].split()))
nr=int(lines[2])
records=[]
for ln in lines[3:3+nr]:
    if ln.strip():
        a,b=ln.split(); records.append((int(a),int(b)))
maxpos=maxpos_override or maxLen
SMAX=30
targets={}
for k,d in records:
    for s in range(3,SMAX+1):
        L=k-1-s
        if 1<=L<=maxpos:
            targets.setdefault(L,[]).append((k,s,d))
W=max(maxWeight,maxpos)+16
warr=np.arange(W)
ln2=np.log(2.0)
ch=np.zeros(W);cl=np.zeros(W);mh=np.zeros(W);ml=np.zeros(W)
ch[0]=1.0
t0=time.time()
out=open(outcsv,'w')
out.write('length,gap_sum,prefix_length,prefix_weight,mean_memory,count_prob\n')
nw=0
for pos in range(maxpos):
    npos=pos+1
    mwv=minw[npos] if npos<len(minw) else 0
    nch=np.zeros(W);ncl=np.zeros(W);nmh=np.zeros(W);nml=np.zeros(W)
    act=(ch!=0)|(cl!=0)
    ms=act&(warr>=mwv)
    nch[ms]+=ch[ms];ncl[ms]+=cl[ms]
    nmh[ms]+=mh[ms];nml[ms]+=ml[ms]
    srcm=act&(warr+1>=mwv)
    srcw=warr[srcm]
    if len(srcw):
        h=P*srcw-Q*pos
        incr=np.exp(-h*ln2/Q)   # memory increment of this inc-step
        idx=srcw+1
        c1h,c1e=two_sum(nch[idx],ch[srcm])
        nch[idx]=c1h; ncl[idx]=ncl[idx]+c1e+cl[srcm]
        # memory sum: each path's memory grows by incr — new memsum = memsum_src + count_src*incr
        add=mh[srcm]+ch[srcm]*incr
        m1h,m1e=two_sum(nmh[idx],add)
        nmh[idx]=m1h; nml[idx]=nml[idx]+m1e+ml[srcm]
    mx=nch.max()
    if mx>1.0:
        e=int(np.floor(np.log2(mx)))+1
        fac=2.0**(-e)
        ch=nch*fac;cl=ncl*fac;mh=nmh*fac;ml=nml*fac
    else:
        ch=nch;cl=ncl;mh=nmh;ml=nml
    if npos in targets:
        tot=ch.sum()+cl.sum()
        for k,s,d in targets[npos]:
            w0=d-2
            pb=ch[w0]/tot
            if pb==0:
                out.write(f'{k},{s},{npos},{w0},nan,0\n')
            else:
                mm=(mh[w0]+ml[w0])/ch[w0]
                out.write(f'{k},{s},{npos},{w0},{mm:.15g},{pb:.15g}\n')
            nw+=1
out.close()
print(f'mem-scan done {time.time()-t0:.0f}s — {nw} rows -> {outcsv}')
