import math
rho=math.log(2)/math.log(3)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho)

# incremental ballot table to K=220, record ballotWordCount & endpoint dist at checkpoints
dp={0:1}
checkpoints={50,100,150,200,220}
print("K   log2(bwc/2^(H2K))   vs -1.5*log2(K)   [endpoint peak a*]")
for t in range(1,221):
    nd={}
    thr=t*rho
    for w,c in dp.items():
        if c==0: continue
        nw=w
        if nw>thr-1e-12: nd[nw]=nd.get(nw,0)+c
        nw=w+1
        if nw>thr-1e-12: nd[nw]=nd.get(nw,0)+c
    dp=nd
    if t in checkpoints:
        bwc=sum(dp.values())
        norm=bwc/2**(H2*t)
        import math as m
        # effective exponent: norm ~ K^{-p} => p = -log(norm)/log(K)... but 2^(H2K) exact
        # print norm*K^1.5 and norm*K^1
        amax=max(dp); 
        # weighted mean endpoint
        tot=bwc; amean=sum(a*c for a,c in dp.items())/tot
        print(f"K={t}: norm*K^1.5={norm*t**1.5:.4f}  norm*K^1={norm*t:.4f}  amean-Krho={amean-t*rho:.2f}  amax={amax}")
