import math
rho=math.log(2)/math.log(3)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho)

# ballot DP storing endpoint distribution; compute bwc, mean, std of (a-K*rho)
dp={0:1}
for t in range(1,161):
    nd={}
    thr=t*rho
    for w,c in dp.items():
        nw=w
        if nw>thr-1e-12: nd[nw]=nd.get(nw,0)+c
        nw=w+1
        if nw>thr-1e-12: nd[nw]=nd.get(nw,0)+c
    dp=nd
    if t in (40,80,120,160):
        bwc=sum(dp.values())
        xs=[a-t*rho for a in dp]
        # weighted mean/std of clearance x=a-t*rho
        mean=sum((a-t*rho)*c for a,c in dp.items())/bwc
        var=sum(((a-t*rho)-mean)**2*c for a,c in dp.items())/bwc
        std=math.sqrt(var)
        norm=bwc/2**(H2*t)
        print(f"K={t}: bwc*sqrt? norm={norm:.3e} norm*K={norm*t:.4f} norm*K^1.5={norm*t**1.5:.3f} clearance mean={mean:.2f} std={std:.2f} (std/sqrtK={std/math.sqrt(t):.3f})")
