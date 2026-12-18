import math
from itertools import product

def finOnesPrefix(t, w):
    return sum(1 for i in range(t) if w[i]==1)

def ballotPosWords(K):
    # 2^t < 3^(ones in first t) for all 1<=t<=K
    out=[]
    for w in product([0,1], repeat=K):
        ok=True
        for t in range(1,K+1):
            if not (2**t < 3**finOnesPrefix(t,w)):
                ok=False;break
        if ok: out.append(w)
    return out

# our C(L,w0): {0,+1} paths length L ending at w0, w_t*alpha>t i.e. 3^{w_t}>2^t
# boundary: w_t >= floor(t/alpha)+1, alpha=log2(3); equivalently w_t > t*rho
def our_C(L,w0):
    # DP over positions, count paths ending at w0 staying 3^{w_t}>2^t for t=1..L
    # w_t = cumulative ups; step +1 or 0
    # boundary at step t (1-indexed): need 3^{w_t}>2^t  <=> w_t > t*log_3(2)=t*rho
    rho=math.log(2)/math.log(3)
    # dp[w] = count of paths reaching weight w after t steps, all surviving
    dp={0:1}
    for t in range(1,L+1):
        nd={}
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                # after this step, position index is t, weight nw; need nw>t*rho
                if nw > t*rho - 1e-12:  # strict
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp.get(w0,0)

for K in range(1,13):
    bpw=ballotPosWords(K)
    # ballotPosWeight
    from collections import Counter
    cnt=Counter(sum(w) for w in bpw)
    bword=len(bpw)
    # compare ballotPosWeight(K,a) vs our_C(K,a) for a range
    mism=[]
    for a in range(0,K+1):
        bpw_a=cnt.get(a,0)
        oc=our_C(K,a)
        if bpw_a!=oc:
            mism.append((a,bpw_a,oc))
    print(f"K={K}: ballotWordCount={bword}, mismatches ballotPosWeight vs our_C: {mism[:6]}{'...' if len(mism)>6 else ''} total={len(mism)}")
