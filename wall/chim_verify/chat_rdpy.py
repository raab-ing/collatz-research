import cmath, math, sys, random
from collections import defaultdict
theta = math.log2(3.0)
def run(L, nts=48):
    mod=1<<L
    # count N and Fourier simultaneously? counts via integer DP once
    byW=[defaultdict(int) for _ in range(L+1)]
    byW[0][0]=1; N=0
    for W in range(L+1):
        for r,c in list(byW[W].items()):
            if c==0: continue
            if W==L: N+=c; continue
            for a in range(1,L-W+1):
                W2=W+a; r2=r+1
                if W2>=r2*theta-1e-12: break
                byW[W2][r2]+=c
    i3=pow(3,-1,mod); inv3=[1]*(L+2)
    for r in range(1,L+2): inv3[r]=inv3[r-1]*i3%mod
    p2=[1]*(L+1)
    for W in range(1,L+1): p2[W]=p2[W-1]*2%mod
    random.seed(L)
    ts=[random.randrange(1,mod) for _ in range(nts)]
    ts+=[1,2,3,5,7,11,13,17]
    ts+=[(1<<j)+1 for j in range(1,min(L,14))]
    ts+=[mod//2+1, mod//3+1, mod//5+1]
    best=0; second=0
    for t in ts:
        byWc=[defaultdict(complex) for _ in range(L+1)]
        byWc[0][0]=1+0j; S=0j
        for W in range(L+1):
            for r,c in list(byWc[W].items()):
                if abs(c)<1e-28: continue
                if W==L: S+=c; continue
                for a in range(1,L-W+1):
                    W2=W+a; r2=r+1
                    if W2>=r2*theta-1e-12: break
                    tn=(t*inv3[r2]%mod)*p2[W]%mod
                    byWc[W2][r2]+=c*cmath.exp(-2j*math.pi*tn/mod)
        v=abs(S)
        if v>best: second=best; best=v
        elif v>second: second=v
    print(f'L={L} N={N} sqrtN={math.sqrt(N):.0f} max|S|={best:.0f} ratio={best/math.sqrt(N):.2f} 2nd={second/math.sqrt(N):.2f}')
for L in [int(x) for x in sys.argv[1:]] or [40]:
    run(L)
