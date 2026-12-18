import math
rho=math.log(2)/math.log(3)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho)

# ballotPosWeight(K,a) via DP; return full row
def ballot_row(K):
    dp={0:1}
    for t in range(1,K+1):
        nd={}
        for w,c in dp.items():
            if c==0: continue
            for dw in (0,1):
                nw=w+dw
                if nw > t*rho - 1e-12:
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp

# bridge survival C(L,w0)/choose(L,w0) for endpoint a=w0
def bridge(K,a):
    row=ballot_row(K)
    return row.get(a,0)/math.comb(K,a)

# For a REAL record-like endpoint: w0 ~ rho*L - 2 + s*rho... use a = ceil(rho*K)+delta
# Actually our w0=d-2, L=k-1-s, and endpoint x_s=rho(s+1)-2 above boundary.
# In w-coords endpoint a=w0, boundary at K*rho. clearance a-K*rho.
for K in [40,60,80]:
    row=ballot_row(K)
    bwc=sum(row.values())
    # find peak endpoint and clearance distribution
    amin=min(row); amax=max(row)
    # bridge for a few clearances above K*rho
    print(f"--- K={K}: ballotWordCount={bwc}, normBallot*K^1.5={bwc/2**(H2*K)*K**1.5:.3f}, a-range[{amin},{amax}], K*rho={K*rho:.2f}")
    for da in [1,2,3,5,8]:
        a=int(math.ceil(K*rho))+da
        if a in row:
            b=row[a]/math.comb(K,a)
            print(f"    a-Krho~{a-K*rho:.1f}: bridge*K={b*K:.4f}")
