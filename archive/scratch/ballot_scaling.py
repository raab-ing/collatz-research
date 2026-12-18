import math
rho=math.log(2)/math.log(3)
# ballotPosWeight(K,a) = C(K,a): DP over t=1..K, weight w, ballot 3^w>2^t i.e. w>t*rho
def ballot_table(K):
    # dp[t][w] but do iteratively; store final row counts by w
    dp={0:1}
    rows=[]
    for t in range(1,K+1):
        nd={}
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                if nw > t*rho - 1e-12:
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
        rows.append(dict(dp))
    return rows

def choose(n,k): return math.comb(n,k)

Kmax=30
rows=ballot_table(Kmax)
print("K  ballotWordCount  *K^1.5/2^(H2K)   [bridge at a=round(rho*K)-2]")
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho)
for K in [10,15,20,25,30]:
    row=rows[K-1]
    bwc=sum(row.values())
    # normBallot = bwc / 2^(H2*K); check *K^1.5
    norm=bwc/(2**(H2*K))
    # bridge at endpoint a = floor(K*rho)-2 (mimic w0=d-2 ~ rho*K-2)
    a=int(K*rho)-2
    bpw=row.get(a,0)
    bridge=bpw/choose(K,a) if choose(K,a)>0 else 0
    print(f"K={K}: bwc={bwc}, normBallot*K^1.5={norm*K**1.5:.4f}, bridge*K={bridge*K:.4f} (a={a})")
